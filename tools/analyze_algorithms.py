#!/usr/bin/env python3
"""Static algorithm catalog. Python 3.9+, standard library only."""
import argparse, ast, collections, hashlib, json, pathlib, re, zipfile

RULES = {
 'search': r'\b(search|astar|a_star|bfs|dfs|backtrack|branch)\w*',
 'optimization': r'\b(optimi[sz]|anneal|genetic|gradient|knapsack|greedy|pareto)\w*',
 'memory': r'\b(cache|lru|lfu|memoiz|bloom|hash|index|trie)\w*',
 'graphs': r'\b(graph|vertex|edge|pagerank|page_rank|topological|dijkstra)\w*',
 'learning': r'\b(train|learn|predict|regression|classif|neural|cluster)\w*',
 'patterns': r'\b(pattern|frequent|similar|association|distance|correlation)\w*',
 'planning': r'\b(schedule|queue|priority|planning|dependency|dependencies)\w*',
 'compression': r'\b(compress|encoding|huffman|entropy|tokeniz)\w*',
 'probability': r'\b(random|probability|bayes|monte_carlo|sampling)\w*',
 'composition': r'\b(recurs|dynamic_programming|divide_and_conquer|combin)\w*',
}

def inputs(p):
 if p.is_file():
  with zipfile.ZipFile(p) as z:
   for i in sorted(z.infolist(),key=lambda x:x.filename):
    if i.filename.endswith('.py') and i.file_size <= 2_000_000:
     yield i.filename,z.read(i)
 else:
  for f in sorted(p.rglob('*.py')):
   if f.is_file() and not f.is_symlink() and f.stat().st_size<=2_000_000 and not any(x in {'.git','.venv','venv','__pycache__'} for x in f.relative_to(p).parts):
    yield f.relative_to(p).as_posix(),f.read_bytes()

def analyze(path,raw):
 t=ast.parse(raw,filename=path); nodes=list(ast.walk(t)); doc=ast.get_docstring(t) or ''; funcs=[]
 for n in nodes:
  if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and not n.name.startswith('test_'):
   d=ast.get_docstring(n) or ''
   funcs.append({'name':n.name,'signature':ast.unparse(n.args),'returns':ast.unparse(n.returns) if n.returns else None,'doc':d[:1200],'line':n.lineno,'end_line':n.end_lineno,'recursive_name_call':any(isinstance(x,ast.Call) and isinstance(x.func,ast.Name) and x.func.id==n.name for x in ast.walk(n))})
 imports=sorted({a.name for n in nodes if isinstance(n,ast.Import) for a in n.names}|{n.module or '' for n in nodes if isinstance(n,ast.ImportFrom)})
 evidence=' '.join([path,doc]+[f['name']+' '+f['doc'] for f in funcs]).lower().replace('-','_')
 tags=[k for k,v in RULES.items() if re.search(v,evidence)]
 complexity=list(dict.fromkeys(re.findall(r'(?:[OoΘΩ]\s*\([^\n)]{1,100}\))',doc+'\n'+'\n'.join(f['doc'] for f in funcs))))
 return {'path':path,'sha256':hashlib.sha256(raw).hexdigest(),'lines':len(raw.splitlines()),'doc':doc[:1800],'functions':funcs,'imports':imports,'tags_heuristic':tags,'complexity_claims':complexity,'loops':sum(isinstance(n,(ast.For,ast.While,ast.AsyncFor)) for n in nodes),'branches':sum(isinstance(n,ast.If) for n in nodes),'examples': [s.strip() for s in (doc+'\n'+'\n'.join(f['doc'] for f in funcs)).splitlines() if s.strip().startswith('>>>')][:8]}

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=pathlib.Path);p.add_argument('--out',type=pathlib.Path,default=pathlib.Path('algorithm_report'));a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
 records=[];errors=[];seen=set();duplicates=0
 for path,raw in inputs(a.source):
  h=hashlib.sha256(raw).hexdigest()
  if h in seen: duplicates+=1;continue
  seen.add(h)
  try: records.append(analyze(path,raw))
  except Exception as e: errors.append({'path':path,'error':str(e)})
 tags=collections.Counter(t for r in records for t in r['tags_heuristic']); summary={'files':len(records),'duplicates':duplicates,'parse_errors':errors,'tag_counts':dict(tags),'limitations':'Static analysis only; tags are heuristics, complexity claims are extracted not verified; no code executed. Files above 2 MB skipped.'}
 (a.out/'catalog.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in records),encoding='utf-8')
 lines=['# Algorithm discovery report','',json.dumps(summary,ensure_ascii=False,indent=2),'','## Mechanism index']
 for tag in RULES:
  lines+=['',f'### {tag} ({tags[tag]})']
  candidates=[r for r in records if tag in r['tags_heuristic']]; candidates.sort(key=lambda r:(not bool(r['doc']),len(r['tags_heuristic']),r['lines'],r['path']))
  for r in candidates[:20]:
   desc=' '.join(r['doc'].split())[:220] or next((' '.join(f['doc'].split())[:220] for f in r['functions'] if f['doc']),'')
   lines.append(f"- {r['path']} | {desc} | functions: "+', '.join(f['name'] for f in r['functions'][:6]))
 lines+=['','## Complete compact inventory']
 for r in records:
  lines.append(f"- {r['path']} | {','.join(r['tags_heuristic']) or 'unclassified'} | "+', '.join(f['name'] for f in r['functions'][:5]))
 (a.out/'REPORT.md').write_text('\n'.join(lines)+'\n',encoding='utf-8');(a.out/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
 with zipfile.ZipFile(a.out/'ALGORITHM_REPORT.zip','w',zipfile.ZIP_DEFLATED) as z:
  for name in ['REPORT.md','catalog.jsonl','summary.json']:z.write(a.out/name,name)
 print(json.dumps(summary,ensure_ascii=False,indent=2));print('Send:',a.out/'ALGORITHM_REPORT.zip')
if __name__=='__main__':main()
