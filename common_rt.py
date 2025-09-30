import os, math
from typing import List, Tuple, Dict
from math import ceil
import matplotlib.pyplot as plt

Task = Tuple[str,int,int,int]

def ensure_images_dir() -> str:
    img_dir = os.path.join(os.getcwd(), "images")
    os.makedirs(img_dir, exist_ok=True)
    return img_dir

def lcm(a: int, b: int) -> int:
    return abs(a*b)//math.gcd(a,b) if a and b else 0

def lcm_list(vals: List[int]) -> int:
    r = 1
    for v in vals:
        r = lcm(r, v)
    return r

def rta_fixed_priority(tasks_sorted: List[Task]) -> List[Tuple[str,int,bool]]:
    res = []
    for i,(n,C,T,D) in enumerate(tasks_sorted):
        R_prev = -1
        R = C
        while R != R_prev:
            I = 0
            for j in range(i):
                Cj,Tj = tasks_sorted[j][1], tasks_sorted[j][2]
                I += ceil(R / Tj) * Cj
            R_prev = R
            R = C + I
            if R > D: break
        res.append((n, R, R <= D))
    return res

def simulate_fixed_priority(tasks_sorted: List[Task], horizon: int) -> List[Tuple[str,int,int]]:
    rem = {n:0 for (n,_,_,_) in tasks_sorted}
    releases = {n:[] for (n,_,T,_) in tasks_sorted}
    for (n,C,T,D) in tasks_sorted:
        k=0
        while k*T < horizon:
            releases[n].append(k*T)
            k+=1
    segs=[]; cur=None; start=0
    for t in range(horizon):
        for (n,C,T,D) in tasks_sorted:
            if t in releases[n]: rem[n]+=C
        chosen=None
        for (n,C,T,D) in tasks_sorted:
            if rem[n]>0:
                chosen=n; break
        name = chosen if chosen is not None else "IDLE"
        if name != cur:
            if cur is not None: segs.append((cur,start,t))
            cur=name; start=t
        if chosen is not None: rem[chosen]-=1
    if cur is not None: segs.append((cur,start,horizon))
    return segs

def simulate_edf(tasks: List[Task], horizon: int) -> List[Tuple[str,int,int]]:
    rel=[]
    for (n,C,T,D) in tasks:
        k=0
        while k*T < horizon:
            rel.append((k*T,n,C,D)); k+=1
    rel.sort()
    jobs={}; jid=0; i=0
    segs=[]; cur=None; start=0
    for t in range(horizon):
        while i<len(rel) and rel[i][0]==t:
            _,n,C,D = rel[i]
            jobs[jid]={"name":n,"rem":C,"ddl":t+D}; jid+=1; i+=1
        ready=[j for j in jobs if jobs[j]["rem"]>0]
        if ready:
            ch=min(ready, key=lambda j: jobs[j]["ddl"])
            name=jobs[ch]["name"]; jobs[ch]["rem"]-=1
        else:
            name="IDLE"
        if name != cur:
            if cur is not None: segs.append((cur,start,t))
            cur=name; start=t
    if cur is not None: segs.append((cur,start,horizon))
    return segs

def simulate_llf(tasks: List[Task], horizon: int) -> List[Tuple[str,int,int]]:
    rel=[]
    for (n,C,T,D) in tasks:
        k=0
        while k*T < horizon:
            rel.append((k*T,n,C,D)); k+=1
    rel.sort()
    segs=[]; cur=None; start=0
    jobs=[]; i=0
    for t in range(horizon):
        while i<len(rel) and rel[i][0]==t:
            _,n,C,D = rel[i]
            jobs.append({"name":n,"rem":C,"ddl":t+D}); i+=1
        ready=[j for j in jobs if j["rem"]>0]
        if ready:
            ch=min(ready, key=lambda j: (j["ddl"]-t)-j["rem"])
            ch["rem"]-=1; name=ch["name"]
        else:
            name="IDLE"
        if name != cur:
            if cur is not None: segs.append((cur,start,t))
            cur=name; start=t
    if cur is not None: segs.append((cur,start,horizon))
    return segs

def plot_gantt(segs: List[Tuple[str,int,int]], title: str, outfile: str):
    rows: Dict[str,List[Tuple[int,int]]] = {}
    for (name,s,e) in segs:
        rows.setdefault(name, []).append((s,e))
    names=list(rows.keys())
    fig = plt.figure(figsize=(10, 2+0.4*len(names)))
    ax = plt.gca()
    y=10; yt=[]; yl=[]
    for nm in names:
        for (s,e) in rows[nm]:
            ax.barh(y, e-s, left=s)
        yt.append(y); yl.append(nm); y+=10
    ax.set_xlabel("Tempo"); ax.set_yticks(yt); ax.set_yticklabels(yl)
    ax.set_title(title); ax.grid(True, axis='x', linestyle='--', linewidth=0.5)
    fig.tight_layout()
    img_dir = ensure_images_dir()
    path = os.path.join(img_dir, os.path.basename(outfile))
    fig.savefig(path, dpi=120); plt.close(fig)
    return path

def plot_line(xs, ys, title, xlabel, ylabel, outfile):
    fig = plt.figure(figsize=(10,4))
    ax = plt.gca()
    ax.plot(xs, ys)  # one plot, no explicit colors
    ax.set_title(title); ax.set_xlabel(xlabel); ax.set_ylabel(ylabel)
    ax.grid(True, linestyle='--', linewidth=0.5)
    fig.tight_layout()
    img_dir = ensure_images_dir()
    path = os.path.join(img_dir, os.path.basename(outfile))
    fig.savefig(path, dpi=120); plt.close(fig)
    return path
