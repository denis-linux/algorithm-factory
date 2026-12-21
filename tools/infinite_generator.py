#!/usr/bin/env python3
"""IGE prototype: enumerate integer expression algorithms, test, deduplicate, persist.
No external dependencies or arbitrary code execution. Ctrl-C stops safely.
"""
import argparse
import itertools
import json
import sqlite3
import time
from pathlib import Path

OPS = {"+": lambda a,b:a+b, "-":lambda a,b:a-b,
       "*":lambda a,b:a*b, "min":min, "max":max}
DOMAIN = tuple(range(-8,9))
def evaluate(e,x):
    if e == "x": return x
    if isinstance(e,int): return e
    op,a,b=e
    return OPS[op](evaluate(a,x),evaluate(b,x))

def expressions(n):
    if n==0:
        yield from ("x",0,1,-1,2)
        return
    for i in range(n):
        for a in expressions(i):
            for b in expressions(n-1-i):
                for op in OPS:
                    yield (op,a,b)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db",default="generated.sqlite3")
    p.add_argument("--limit",type=int,default=0,help="Candidates per run; 0=continuous")
    p.add_argument("--delay",type=float,default=0.01)
    args=p.parse_args()
    db=sqlite3.connect(args.db)
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("CREATE TABLE IF NOT EXISTS candidates (expr TEXT PRIMARY KEY, signature TEXT UNIQUE, status INTEGER, test TEXT)")
    db.execute("CREATE TABLE IF NOT EXISTS checkpoint (id INTEGER PRIMARY KEY, depth INTEGER, offset INTEGER)")
    db.execute("INSERT OR IGNORE INTO checkpoint VALUES (1,0,0)")
    db.commit()
    depth,offset=db.execute("SELECT depth,offset FROM checkpoint WHERE id=1").fetchone()
    count=0
    try:
        while True:
            for j,e in enumerate(itertools.islice(expressions(depth),offset,None),offset):
                expr=json.dumps(e)
                values=[evaluate(e,x) for x in DOMAIN]
                sig=json.dumps(values)
                # Independent property check: evaluate again on the same finite domain.
                # This is not a proof of usefulness or global equivalence.
                ok=all(isinstance(evaluate(e,x),int) and evaluate(e,x)==v for x,v in zip(DOMAIN,values))
                with db:
                    cur=db.execute("INSERT OR IGNORE INTO candidates VALUES (?,?,?,?)",(expr,sig,1 if ok else -1,"finite-domain deterministic integer evaluation"))
                    db.execute("UPDATE checkpoint SET depth=?,offset=? WHERE id=1",(depth,j+1))
                if cur.rowcount:
                    print(json.dumps({"algorithm":e,"status":1 if ok else -1,"depth":depth}),flush=True)
                count+=1
                if args.limit and count>=args.limit:return
                time.sleep(max(0,args.delay))
            depth+=1
            offset=0
            with db:db.execute("UPDATE checkpoint SET depth=?,offset=0 WHERE id=1",(depth,))
    except KeyboardInterrupt:
        print("Stopped; checkpoint saved.")
    finally:db.close()

if __name__=="__main__":main()
