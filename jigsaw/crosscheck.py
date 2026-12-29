"""单环版本排除 229 黑格。与 jigsaw.py 放在同一目录。
依赖 ortools 9.15.6755。全部实例要求求解器明确返回 INFEASIBLE。
"""
from collections import Counter
from itertools import product
from jigsaw import regular, data, inverse, rotate, edges, corners, bounds
from ortools.sat.python import cp_model

# 逐层回溯动态规划中达到上界的全部取色。若一段前缀在该状态未达到
# 最大值，可以换成具有更大面积的同状态前缀，与最终面积取最大矛盾。
def selected():
    tables=[{(0,0,0,0,0):0}]
    for p in sorted(regular):
        table=tables[-1]
        after={}
        for a,b,w,c,k,v in [data(p),data(inverse(p))]:
            for (x,y,m,r,t),hi in table.items():
                key=min(20,x+a),min(8,y+b),m^w,(r+c)%4,t+k
                after[key]=max(after.get(key,-1),hi+v)
        tables.append(after)
    def back(i, key, suffix):
        if i==0:
            yield suffix
            return
        p=sorted(regular)[i-1]
        hi=tables[i][key]
        X,Y,M,R,T=key
        for q in [p,inverse(p)]:
            a,b,w,c,k,v=data(q)
            for x in range(X-a, X+1 if X==20 else X-a+1):
                for y in range(Y-b,Y+1 if Y==8 else Y-b+1):
                    prev=(x,y,M^w,(R-c)%4,T-k)
                    if tables[i-1].get(prev,-1000)==hi-v:
                        yield from back(i-1,prev,[q]+suffix)
    yield from back(44,(20,8,0,0,4),[])

def rotations(q):
    out=set()
    for i in range(4):
        out.add(q)
        q=rotate(q)
    return sorted(out)

def exclude(ts):
    # 选一块的一个朝向放在 i，编号按行先列后，从 0 开始。
    m=cp_model.CpModel()
    places=[i for i in range(49) if i not in corners and i!=24]
    possible={i:[] for i in places}
    owned=[[] for j in ts]
    for i in places:
        r,c=divmod(i,7)
        a,b=min(r,6-r),min(c,6-c)
        for j,t in enumerate(ts):
            w=edges(t).count('000')
            # 整体旋转和整体镜像后，唯一三白块在位置1，额外白边向下。
            if (w==3)!=(i==1):continue
            if (w>=2)!=(a+b==1):continue
            if (w>0)!=(not a or not b or i==8):continue
            for p in rotations(t):
                e=edges(p)
                if i==1 and e[2]!='000':continue
                if i==8 and e[0]!='000':continue
                sides=zip(e,[i-7,i+1,i+7,i-1],[r==0,c==6,r==6,c==0])
                if any((s!='000' and (x in corners or outside)) or
                       (s!='111' and x==24) for s,x,outside in sides):continue
                v=m.new_bool_var('')
                owned[j].append(v)
                possible[i].append((v,p,e))
        m.add_exactly_one([v for v,p,e in possible[i]])
    for vs in owned:
        m.add_exactly_one(vs)
    # 每条接缝的 3 格都必须相同。edges 已按相同方向读边。
    for i in places:
        for d,other in ((0,i-7),(3,i-1)):
            if other not in possible or (d==3 and i%7==0):continue
            for s in map(''.join,product('01',repeat=3)):
                m.add(sum(v for v,p,e in possible[i] if e[d]==s)==
                      sum(v for v,p,e in possible[other] if e[d^2]==s))
    # 接缝两侧相邻行或列完全相同，可合并成一行或一列，不改变色块连通性。
    points=list(product(range(15),repeat=2))
    black={q:m.new_bool_var('') for q in points}
    assigned=set()
    for i in places:
        r,c=divmod(i,7)
        for j in range(9):
            q=(2*r+j//3,2*c+j%3)
            if q in assigned:continue
            assigned.add(q)
            m.add(black[q]==sum(v for v,p,e in possible[i] if p[j]=='1'))
    for q in points:
        if q not in assigned:
            m.add(black[q]==int(q==(7,7)))
    # 取黑色中心、白色左上角为根。每个非根格子必须有一条指向同色且
    # 秩更小的邻格的边。若同色连通，按与根的最短距离赋秩，至多224。
    rank={q:m.new_int_var(0,224,'') for q in points}
    for q in points:
        if q in [(7,7),(0,0)]:continue
        x,y=q
        opts=[]
        for u in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]:
            if u not in black:continue
            arc=m.new_bool_var('')
            opts.append(arc)
            m.add(rank[q]>rank[u]).only_enforce_if(arc)
            m.add(black[u]==black[q]).only_enforce_if(arc)
        m.add_exactly_one(opts)
    solver=cp_model.CpSolver()
    solver.parameters.num_workers=3
    status=solver.solve(m)
    if status!=cp_model.INFEASIBLE:
        raise RuntimeError('不能排除，求解器返回 '+solver.status_name(status))
    return solver.status_name(status)

def candidates():
    assert bounds()[1][1]==229
    sets=list(selected())
    assert len(sets)==len({tuple(ts) for ts in sets})==92
    groups=Counter()
    filtered=[]
    for ts in sets:
        assert sum(p.count('1') for p in ts)==213
        w=Counter(edges(p).count('000') for p in ts)
        adjacent=sum(data(p)[1] for p in ts)
        assert adjacent==8
        groups[(44-w[0],w[2],w[3],w[4])]+=1
        if 44-w[0]==21:
            filtered.append(ts)
    print(groups, flush=True)
    assert groups=={(20,6,2,0):62,(20,8,1,0):14,(21,7,1,0):16}
    # 20块有白边时，三白块的多余白边必须接内圈或外圈中段。内圈无白边，
    # 外圈中段只有向外的白边，或有一块两白对边的拼块（仅能向内、外）。
    return filtered

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('请勿使用 -O 关闭断言')
    for n,ts in enumerate(candidates(),1):
        print(n,exclude(ts),flush=True)
    print('单环版不可能有 229 格，最大值为 228。')
