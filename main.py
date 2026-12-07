import os

# Duplicate-file finder in one line: hash every file under ".", sort the
# (hash, path) pairs so identical files sit side by side, then groupby
# collects each hash's files; groups with 2+ members are printed with the
# bytes you'd reclaim by deleting all but one copy of each.
ENTRY = "import hashlib,os,itertools as i;print('\\n'.join(f'{os.path.getsize(g[0][1])*(len(g)-1)}B wasted: '+' = '.join(p for _,p in g) for _,g in ((k,list(v)) for k,v in i.groupby(sorted((hashlib.md5(open(p,'rb').read()).hexdigest(),p) for r,_,fs in os.walk('.') for f in fs for p in [os.path.join(r,f)]),lambda t:t[0])) if len(g)>1) or 'no duplicates')"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
