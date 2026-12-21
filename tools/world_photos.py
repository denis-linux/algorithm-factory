#!/usr/bin/env python3
"""Collect candidate real-world photos from Commons, with provenance.
JPEG is a heuristic, not proof of photographic authenticity.
"""
import argparse, hashlib, json, os, sqlite3, time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlencode

p=argparse.ArgumentParser()
p.add_argument("--db",default="generated.sqlite3")
p.add_argument("--directory",default="world_photos")
p.add_argument("--limit",type=int,default=0)
p.add_argument("--max-gb",type=float,default=10)
p.add_argument("--delay",type=float,default=3)
a=p.parse_args()
root=Path(a.directory)
root.mkdir(parents=True,exist_ok=True)
db=sqlite3.connect(a.db,timeout=30)
db.execute("CREATE TABLE IF NOT EXISTS photos (sha TEXT PRIMARY KEY, path TEXT, source TEXT, metadata TEXT, status INTEGER DEFAULT 0)")
db.commit()
agent=os.getenv("COMMONS_USER_AGENT","AlgorithmFactoryPhotoCollector/1.0 (https://github.com/denis-linux/algorithm-factory)")
def get(url,limit):
    with urlopen(Request(url,headers={"User-Agent":agent}),timeout=60) as r:
        data=r.read(limit+1)
        if len(data)>limit: raise ValueError("response too large")
        return data
params=dict(action="query",format="json",generator="random",grnnamespace=6,grnlimit=10,prop="imageinfo",iiprop="url|mime|extmetadata",iiurlwidth=768)
count=0
used=sum(f.stat().st_size for f in root.glob("*.jpg"))
try:
    while not a.limit or count<a.limit:
        try:
            pages=json.loads(get("https://commons.wikimedia.org/w/api.php?"+urlencode(params),8_000_000)).get("query",{}).get("pages",{})
            for page in pages.values():
                info=page.get("imageinfo",[{}])[0]
                meta=info.get("extmetadata",{})
                license=meta.get("LicenseShortName",{}).get("value","")
                if info.get("mime")!="image/jpeg" or not license.startswith(("CC BY","CC0","Public domain")):continue
                url=info.get("thumburl")
                if not url or not url.startswith("https://upload.wikimedia.org/"):continue
                source=info.get("descriptionurl",info.get("url",""))
                if db.execute("SELECT 1 FROM photos WHERE source=?",(source,)).fetchone():continue
                time.sleep(max(1,a.delay))
                data=get(url,5_000_000)
                if not data.startswith(b"\xff\xd8"):continue
                sha=hashlib.sha256(data).hexdigest()
                if db.execute("SELECT 1 FROM photos WHERE sha=?",(sha,)).fetchone():continue
                if used+len(data)>a.max_gb*1e9:raise SystemExit("Disk budget reached")
                path=root/(sha+".jpg")
                path.write_bytes(data)
                with db:db.execute("INSERT OR IGNORE INTO photos VALUES (?,?,?,?,0)",(sha,str(path),source,json.dumps({"title":page.get("title"),"imageinfo":info},ensure_ascii=False)))
                used+=len(data)
                count+=1
                print(count,source,flush=True)
                if a.limit and count>=a.limit:break
            time.sleep(max(1,a.delay))
        except (OSError,ValueError) as e:
            print("Retry in 60s:",e,flush=True)
            time.sleep(60)
except KeyboardInterrupt:
    print("Stopped")
finally:db.close()
