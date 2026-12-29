"""验证 Hauke Reddmann 2021 年拼图题的极值。Python 3，纯标准库。
原题 https://puzzling.stackexchange.com/questions/111704/a-math-based-jigsaw
每块以 9 位表示，左上到右下逐行读，1 为黑。请勿用 -O 关闭断言。
"""
from itertools import product

def rotate(p):
    return ''.join(p[i] for i in (6,3,0,7,4,1,8,5,2))

def inverse(p):
    return p.translate(str.maketrans('01','10'))

def canonical(p):
    choices = []
    for _ in range(4):
        choices.extend([p, inverse(p)])
        p = rotate(p)
    return min(choices)

def windows(p):
    for i in (0,1,3,4):
        yield ''.join(p[i+j] for j in (0,1,3,4))

def valid(p):
    return all(q not in ('0110','1001') for q in windows(p))

def edges(p):
    return p[:3], p[2::3], p[6:], p[::3]  # 上右下左，横边从左读，竖边从上读

center = '000010000'
corners = {0:'100010000',6:'001010000',42:'000010100',48:'000010001'}
regular = {canonical(p) for p in map(''.join,product('01',repeat=9)) if valid(p)}
assert len(regular) == 45
regular.remove(canonical(center))

def data(p):
    w = [edge=='000' for edge in edges(p)]
    s = sum(w)
    adjacent = any(w[i] and w[i-1] for i in range(4))
    # 只排除 000/101/000 这一种取色，见证明中的内侧补偿。
    opposite_only = s==2 and not adjacent and p.count('1')==2
    k = sum((q.count('1')==1)-(q.count('1')==3) for q in windows(p))
    c = sum(p[i]=='1' for i in (0,2,6,8))
    return int(s>0 and not opposite_only), int(adjacent), s%2, c%4, k, p.count('1')

def bounds():
    # 状态记录两类白边块数（截断）、白边总数模2、黑角总数模4、转弯差
    # 相同状态只需记录最小和最大面积。暂不要求能排成图，因而给出外界。
    table = {(0,0,0,0,0):(0,0)}
    for p in sorted(regular):
        after = {}
        for a,b,w,c,k,v in [data(p),data(inverse(p))]:
            for (x,y,m,r,t),(lo,hi) in table.items():
                key = min(20,x+a),min(8,y+b),m^w,(r+c)%4,t+k
                L,H = after.get(key,(500,-1))
                after[key] = min(L,lo+v),max(H,hi+v)
        table = after
    simple = [z for k,z in table.items() if k[:4]==(20,8,0,0)]
    hard = table[20,8,0,0,4]
    return [(min(L for L,H in simple)+9, max(H for L,H in simple)+16),
            (hard[0]+9,hard[1]+16)]

def connected(cells):
    remaining = cells.copy()
    stack = [remaining.pop()]
    while stack:
        x,y=stack.pop()
        for q in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]:
            if q in remaining:
                remaining.remove(q)
                stack.append(q)
    return not remaining

def verify(raw, hard):
    pieces=raw.split()
    assert len(pieces)==49 and all(len(p)==9 and set(p)<={'0','1'} for p in pieces)
    assert all(pieces[i]==p for i,p in corners.items())
    assert pieces[24] in (center,inverse(center))
    ordinary = [i for i in range(49) if i not in corners and i!=24]
    assert {canonical(pieces[i]) for i in ordinary}==regular and len(ordinary)==44
    for i,p in enumerate(pieces):
        r,c=divmod(i,7)
        T,R,B,L=edges(p)
        if c: assert L==edges(pieces[i-1])[1]
        if r: assert T==edges(pieces[i-7])[2]
        if i not in corners:
            if c==0: assert L=='000'
            if c==6: assert R=='000'
            if r==0: assert T=='000'
            if r==6: assert B=='000'
    if hard:
        assert sum(data(pieces[i])[4] for i in ordinary)==4
        # 先完全挖去特殊块，再把特殊块填成周边底色，两种口径分别验连通性。
        board={(3*(i//7)+j//3,3*(i%7)+j%3):pieces[i][j]
               for i in ordinary for j in range(9)}
        for color in '01':
            assert connected({q for q,v in board.items() if v==color})
        for i in [*corners,24]:
            for j in range(9):
                board[3*(i//7)+j//3,3*(i%7)+j%3]=pieces[i][0] if i==24 else '0'
        for color in '01':
            assert connected({q for q,v in board.items() if v==color})
    return sum(p.count('1') for p in pieces)

layouts = {
    146:"""
100010000 000001001 000100100 000011001 000110100 000000000 001010000
000010010 001011010 100101001 001101101 100101100 000111010 000110010
010000010 010000001 001001100 101100000 100000001 010000101 010000100
010000011 001001101 100100100 000010000 001000011 101000101 100000100
011000010 101000011 100001101 000100111 011000100 101001001 100100110
010000000 011000011 101000100 111010000 100001011 001101100 110110000
000010100 011001000 100111000 000111000 011110000 100000000 000010001
""",
    241:"""
100010000 000011010 000111010 000111001 000111111 000110100 001010000
000001011 010111110 010111010 001111010 111111010 100111001 000100100
011011001 110111101 010110111 010011111 010111101 001111100 100110010
001011010 101111001 111111111 111101111 101111100 100111011 010110110
010010011 001011110 111110011 111010111 100001101 011111110 110110010
011010000 110011011 011111111 111111101 101101101 110100110 010010000
000010100 011000000 111011000 101111000 101101000 110110000 000010001
""",
    161:"""
100010000 000011011 000111110 000101000 000110010 000000000 001010000
000011001 011110100 110010011 000001111 010111100 000110000 000000010
001000001 100000101 011010110 111010000 100000010 000001011 010110110
001011010 101111001 110100100 000010000 010010010 011010011 110000100
010010011 001001100 100111010 000111010 010111010 011110011 100000110
011000000 100000001 010000100 010000011 010010111 011000100 110010000
000010100 001001000 100111000 011110000 111000000 100000000 000010001
""",
    228:"""
100010000 000011000 000111010 000111001 000100101 000010110 001010000
000011010 000101001 010111111 001100110 101000010 110011011 000110100
010011011 001111100 111100001 110011111 010111110 011111001 100110110
011011010 100111011 001101101 111101111 110111101 001100101 110000110
010000011 011000110 101001011 111111111 101101101 101111101 110100110
011011000 110111011 011111111 111110111 101000101 101000110 110000000
000010100 011000000 111011000 111111000 101111000 110100000 000010001
""",
}

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('请勿使用 -O 关闭断言')
    for n,raw in layouts.items():
        assert verify(raw, n in (161,228))==n
        print('通过拼图验证，黑格数',n)
    b=bounds()
    assert b==[(146,241),(161,229)]
    print('普通版上下界，含端点',b[0])
    print('单环版初步界，含端点',b[1])
    print('下一步运行 exclude.py 排除 229。')
