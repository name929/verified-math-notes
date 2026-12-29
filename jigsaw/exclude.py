"""排除单环版的 229。Python 3.10+，与 jigsaw.py 放在一起。"""
from jigsaw import *
import sys
FULL = "--full" in sys.argv
from collections import Counter,defaultdict
from itertools import combinations
def choices():
    # 全部动态规划前缀。若总面积为229，普通块必须取到最优上界213。
    layers = [{(0,0,0,0,0):(0,0)}]
    seq = sorted(regular)
    def add(state,feat):
        x,y,m,r,t=state
        a,b,w,c,k,v=feat
        return min(20,x+a),min(8,y+b),m^w,(r+c)%4,t+k
    for p in seq:
        d={}
        for feat in [data(p),data(inverse(p))]:
            for state,(lo,hi) in layers[-1].items():
                key=add(state,feat)
                a,b=d.get(key,(500,-1))
                d[key]=min(a,lo+feat[-1]),max(b,hi+feat[-1])
        layers.append(d)
    goal=(20,8,0,0,4)
    # 回溯极值路径，分层从末端向前，保留拼块取色
    reachable={goal}
    links=[]
    for i,p in reversed(list(enumerate(seq))):
        d={}
        for t in [p,inverse(p)]:
            f=data(t)
            for q,(_,hi) in layers[i].items():
                k=add(q,f)
                if k in reachable and hi+f[-1]==layers[i+1][k][1]:
                    d.setdefault(k,[]).append((q,t))
        reachable={q for a in d.values() for q,t in a}
        links.append(d)
    def gen(i,key):
        if i==len(seq):
            yield []
            return
        for q,t in links[i][key]:
            for v in gen(i+1,q):
                yield v+[t]
    return list(gen(0,goal))
def kind(c): # 四角顺时针，四种旋转视为相同
    return min(c[i:]+c[:i] for i in range(4))

def cs(p):
    return p[0]+p[2]+p[8]+p[6]

one='0001'
regpos=[i for i in range(49) if i not in corners and i!=24]
def outer(i):
    r,c=divmod(i,7)
    return r in (0,6) or c in (0,6)
def entry(g):
    outside,inside=Counter(),Counter()
    for u in g:
        (outside if '000' in edges(u) else inside)[kind(cs(u))]+=1
    # 推出唯一内层白边块的黑角数，外圈20块在公共点的黑角总数必为偶数
    assert sum(k.count('1')*v for k,v in outside.items())%2==1
    # 该块至少两白角，故只有一个黑角
    outside[one]-=1
    inside[one]+=1
    return outside,inside

def profiles(outside,inside):
    # 先定 6 x 6 内部交点。四个角固定白，中央四点黑。外侧16个和其余12个点分组。
    total=1+sum(p.count('1')*n for p,n in (outside+inside).items())//4
    outercount=sum(p.count('1')*n for p,n in outside.items())//2
    innercount=total-4-outercount
    assert outercount in (12,13) and innercount==7
    center4={8*r+c for r in (3,4) for c in (3,4)}
    outer16=[8*r+c for r in range(1,7) for c in range(1,7)
             if (r in (1,6))!=(c in (1,6))]
    inner12=[8*r+c for r in range(2,6) for c in range(2,6) if 8*r+c not in center4]
    # 按行编码，6个内部交点为一行。每对相邻行贡献5个内层块。
    # 每类角型用一个32进制位，25个内块无进位。
    code={p:32**i for i,p in enumerate(sorted({kind(''.join(s)) for s in product('01',repeat=4)}))}
    need=sum(code[p]*n for p,n in inside.items())+code['1111']  # 加回中心
    def row(a,b):
        u,v=format(a,'06b'),format(b,'06b')
        return sum(code[kind(u[j:j+2]+v[j:j+2][::-1])] for j in range(5))
    rows=[[row(a,b) for b in range(64)] for a in range(64)]
    def bits(points):
        z=[0]*6
        for i in points:
            r,c=divmod(i,8)
            z[r-1]|=1<<(6-c)
        return tuple(z)
    mid=[bits(center4.union(s)) for s in combinations(inner12,innercount)]
    for ring in combinations(outer16,outercount):
        if 10 in ring and 17 in ring:continue # 三白边块通过旋转落在位置 1 或 7
        t,u,v,w,x,y=bits(ring)
        for _,a,b,c,d,_ in mid:
            a|=u;b|=v;c|=w;d|=x
            if rows[t][a]+rows[a][b]+rows[b][c]+rows[c][d]+rows[d][y]!=need:continue
            grid=['0'*8]+['0'+format(r,'06b')+'0' for r in (t,a,b,c,d,y)]+['0'*8]
            z={}
            for i in regpos:
                r,h=divmod(i,7)
                z[i]=grid[r][h:h+2]+grid[r+1][h:h+2][::-1]
            if Counter(kind(z[i]) for i in z if outer(i))==outside:
                yield z

def test(g,patterns):
    # 固定四角后，每一格只有少数旋转候选。用位集表示，并递归枚举。
    variants=[]; masks=defaultdict(int); bykind=defaultdict(int)
    for j,t in enumerate(g):
        S=set()
        for _ in range(4):S.add(t);t=rotate(t)
        for s in sorted(S):
            i=len(variants);variants.append((j,s))
            masks[j]|=1<<i
            bykind[cs(s)]|=1<<i
    N=len(variants)
    ed=[edges(t) for j,t in variants]
    off=(-7,1,7,-1)
    choices={}
    for i in regpos:
        r,c=divmod(i,7)
        allowed=0
        for l,(j,s) in enumerate(variants):
            e=ed[l]
            if ('000' in e)!=(outer(i) or i==8):continue
            if e.count('000')==3 and i not in (1,7):continue
            if not all(e[d]=='000' for d,a in enumerate([r==0,c==6,r==6,c==0]) if a):continue
            if any(e[d]!='000' for d,a in enumerate(off) if i+a in corners and (d%2==0 or (i+a)//7==r)):continue
            if any(e[d]!='111' for d,a in enumerate(off) if i+a==24):continue
            allowed|=1<<l
        choices[i]=allowed
    neigh={i:[(i+a,d) for d,a in enumerate(off) if i+a in choices and (d%2==0 or i//7==(i+a)//7)] for i in regpos}
    ok=[[sum(1<<j for j in range(N) if ed[j][d^2]==e[d]) for d in range(4)] for e in ed]
    assigned=dict(corners);assigned[24]=inverse(center)
    stats=[0,0,0]
    # 每段黑白分界线的端点取 22×22 个格点中的两个。不同普通块的接缝没有色差。
    def lines(i,p):
        R,C=divmod(i,7)
        for h in range(9):
            r,c=divmod(h,3)
            z=(3*R+r)*22+3*C+c
            if r<2 and p[h]!=p[h+3]:yield z+22,z+23
            if c<2 and p[h]!=p[h+1]:yield z+1,z+23
    segments={(i,l):list(lines(i,s)) for i in regpos for l,(j,s) in enumerate(variants) if choices[i]>>l&1}
    total=sum(len(list(lines(0,t))) for t in g)
    assert total==224
    def link(paths,added,count):
        # 当前未闭合路径的两端互相配对，全图所有点度数最多为2。
        # 在第224段之前形成闭环，就不可能只产生一条边界。
        paths=paths.copy()
        for a,b in added:
            count+=1
            u=paths.pop(a,a)
            v=paths.pop(b,b)
            if u==b:
                if count<total:return None
            else:paths[u]=v;paths[v]=u
        return paths
    def dfs(opts,free,paths,count):
        stats[0]+=1
        if not opts:
            stats[1]+=1
            raw=' '.join(assigned[i] for i in range(49))
            assert verify(raw,False)==229
            board={(3*(i//7)+j//3,3*(i%7)+j%3):assigned[i][j] for i in regpos for j in range(9)}
            # 将四角填成白、中心填成黑，检验更宽松的连通条件
            for i in [*corners,24]:
                for j in range(9):board[3*(i//7)+j//3,3*(i%7)+j%3]='1' if i==24 else '0'
            if all(connected({q for q in board if board[q]==v}) for v in '01'):
                stats[2]+=1
                print(raw)
            return
        size=N+1
        for place,mask in opts.items():
            m=mask&free
            if not m:return
            if m.bit_count()<size:
                pos,cand,size=place,m,m.bit_count()
        while cand:
            bit=cand&-cand;cand^=bit;l=bit.bit_length()-1
            j,s=variants[l];assigned[pos]=s
            child=opts.copy();del child[pos]
            for h,d in neigh[pos]:
                if h in child:child[h]&=ok[l][d]
            added=segments[pos,l]
            new=paths if FULL else link(paths,added,count)
            if new is not None:dfs(child,free&~masks[j],new,count+len(added))
    for z in patterns:
        dfs({i:choices[i]&bykind[z[i]] for i in regpos},(1<<N)-1,{},0)
    return stats

if __name__=='__main__':
    if not __debug__:raise RuntimeError('不能关闭断言')
    assert bounds()==[(146,241),(161,229)]
    gs=choices()
    assert len(gs)==92
    todo=[]
    for g in gs:
        w=[edges(t).count('000') for t in g]
        assert sum(data(p)[1] for p in g)==8 and w.count(3)>=1 and max(w)==3
        assert sum(w)==30
        if w.count(0)==24:continue # 全部有白边的块都在边框，三白边块多出的一边无处匹配
        assert w.count(0)==23 and w.count(3)==1
        todo.append(g)
    assert len(todo)==16
    cache={};sums=Counter()
    for j,g in enumerate(todo):
        out,inn=entry(g)
        key=tuple(sorted(out.items())),tuple(sorted(inn.items()))
        if key not in cache:cache[key]=list(profiles(out,inn))
        pp=cache[key]
        if not pp:continue
        nodes,full,hard=test(g,pp)
        print('取色组',j+1,'公共角方案',len(pp),'完成匹配的叶节点',full,'单环',hard,flush=True)
        sums.update(dict(patterns=len(pp),full=full,hard=hard))
    print(sums)
    assert sums['hard']==0 and sums['patterns']==672
    if FULL:assert sums['full']==150272
