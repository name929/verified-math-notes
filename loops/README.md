# Complete permutation loops that never reach the identity

**The answer to [MathPages Wanted List, problem 4](https://mathpages.com/home/mwlist.htm) is no.** There are complete loops in both $A_5$ and $S_5$ whose successors enter a nonidentity cycle. The $S_5$ example uses the order of starting positions that reproduces the two numerical examples in [Permutation Loops](https://mathpages.com/home/kmath031/kmath031.htm). The list dates the original problems to 1995.

The proof uses an explicit witness. Six iterations suffice for the main example. An exact equality after a further ten iterations gives an alternative check without any symmetry argument.

## The operation

Let $G$ be a finite group of order $n$. Start with an ordered row $X$ containing every element once, with indices taken modulo $n$. Define

$$
(FX)_i = X_i X_{i+1}\cdots X_{i+n-1}.
$$

All products use the **same old row**. A cyclic shift of the starting row shifts every successor by the same amount. This makes the operation well defined on circular arrangements. Write $X^{(t)}=F^t X$, with $t=0$ at the start. A null row consists entirely of identities and remains null forever.

A permutation is written as the images of 1 through 5. For example, 41523 sends 1 to 4 and 2 to 1. Use $(ab)(j)=a(b(j))$. Under the convention of applying the left factor first, take the inverse of each displayed permutation, leaving their positions unchanged. Indeed $g\mapsto g^{-1}$ is an isomorphism to the group with opposite multiplication. The latter convention reproduces the two finite persistence figures 1009 and 1203 in the source when applied to the source's own arrays.

## A full counterexample in the symmetric group

Read the following [starting row](s5.txt) left to right, then top to bottom, as a single circular list. Its 120 distinct entries are the 120 permutations of five symbols.

```text
51234 35241 54231 14532 35214 13524 34125 13245 43152 45312
12435 12543 43512 35421 32541 35124 24531 15432 15324 24153
45321 43215 52314 13542 34215 23145 41352 51342 52431 53412
34152 14253 51324 25314 53241 42513 54132 42531 54123 12354
31542 24513 53142 51423 32451 42153 45231 32415 51243 15243
32154 31452 14325 13254 43251 25134 21435 23154 52413 21345
24351 54321 34251 23415 12534 53124 35142 34512 23541 42315
52143 24135 45132 53421 23451 31254 43125 12453 41253 54213
15423 14235 41325 24315 42351 15234 53214 13452 41235 21453
43521 35412 15342 21354 12345 45123 25431 21543 13425 25341
32145 54312 31524 25143 41523 25413 23514 45213 21534 42135
14523 32514 41532 52341 31245 14352 52134 51432 31425 34521
```

For any row $Y$, compute $Z=FY$ by the following exact identities.

$$
Z_0=Y_0Y_1\cdots Y_{n-1},\qquad Z_{i+1}=Y_i^{-1} Z_i Y_i.
$$

The second equality moves the first factor to the end. It gives a short way to check the table. In rows 0 through 3 the entries below are just the first six. In rows 4 through 6 the indicated six entries repeat **twenty times**.

| Step | First six permutations | Entire row |
|---:|---|---|
| 0 | `51234 35241 54231 14532 35214 13524` | [input](s5.txt) |
| 1 | `25341 23145 52143 42351 23145 42135` | 120 entries |
| 2 | `51342 51342 32541 32541 12453 14352` | 120 entries |
| 3 | `13425 12453 32415 42351 12534 12534` | 120 entries |
| 4 | `13425 13425 15243 25341 14352 15243` | 20 copies |
| 5 | `42351 32541 25341 31245 52143 42135` | 20 copies |
| 6 | `42351 42351 12534 14235 32415 12534` | 20 copies |

For a repeated block one may raise its product to the number of copies to get the first successor entry. The other entries follow by conjugation. The following minimal Python check verifies the finite calculation directly, including all entries in row 4 and the relation between rows 4 and 6.

```python
from functools import reduce
from itertools import permutations
from pathlib import Path

x = Path("s5.txt").read_text().split()
assert sorted(x) == ["".join(p) for p in permutations("12345")]

def mul(a, b):
    return "".join(a[int(i)-1] for i in b)

def step(x):
    return [reduce(mul, x[i:] + x[:i]) for i in range(len(x))]

for _ in range(4):
    x = step(x)
assert x == "13425 13425 15243 25341 14352 15243".split() * 20
h = "41523"
assert [mul(h, a) for a in step(step(x))] == [mul(a, h) for a in x]
```

Let $C_h$ act on each entry by $g\mapsto h^{-1}gh$, where $h$ is 41523. The check gives

$$
F^2 X^{(4)}=C_h X^{(4)}.
$$

Conjugation respects products, so $FC_h=C_hF$. Induction gives $X^{(4+2k)}=C_h^k X^{(4)}$ for all $k\ge0$. In particular each such row is non-null. If any row had ever been null, all later rows would be null, a contradiction. In fact $h=(1\ 4\ 2)(3\ 5)$ has order six, giving $X^{(16)}=X^{(4)}$ exactly. This disproves the universal assertion.

## A smaller example and a convention check

There are two independent choices of convention. The order of multiplication was addressed above. One can also list the **starting positions** of the cyclic products in reverse order. The source describes moving the last factor to the front when discussing conjugacy. The two numerical examples instead agree with forward order. We settle problem 4 in both conventions by giving a separate $A_5$ counterexample for reverse order. The $S_5$ claim above is for forward order only. Write $F_{\rm back}(X)_i=(FX)_{n-1-i}$. Starting instead at index 0 and then decreasing only rotates the output, which makes no difference on circles.

Both of these additional inputs contain precisely the 60 even permutations, each once. The table gives the entire fourth row as a repeated block. The final column specifies an exact equality of indexed rows under the indicated map.

| Input | Map | Block at step 4 | Copies | Equal rows |
|---|---|---|---:|---|
| [a5.txt](a5.txt) | $F$ | `25413 23451 25413 35214 35421` | 12 | 4 and 64 |
| [a5-backward.txt](a5-backward.txt) | $F_{\rm back}$ | `15243 25341 14352 15243 13425 13425` | 10 | 4 and 16 |

The fourth row is non-null in each case. The indicated equality forces it to recur indefinitely by determinism. Periods here refer to indexed rows. Identifying rows up to rotation can shorten the period.

## How to find and verify the examples

The construction works backwards. Begin by looking for a short repeated block whose orbit closes. For a target row $Z$ under the forward rule, the possible entries of its predecessor row $Y$ at position $i$ are exactly the local candidates

$$
\{g\in G : g^{-1} Z_i g = Z_{i+1}\}.
$$

These local tests together with $\prod_{i=0}^{n-1}Y_i=Z_0$ are necessary and sufficient by the identities above. For intermediate rows restrict all entries to a single conjugacy class, since every successor has that property. To build several predecessor rows at once, take a column of tentative entries as a vertex and connect it to the next column when all local tests hold. Sample closed walks of length $n$ and keep those passing the product tests. For the initial row, match positions to distinct allowed elements in a bipartite graph, again checking the full product. This search need only find one valid row. The proof is independent of the sampling process.

Run `python3 verify.py` in this directory with assertions enabled. It checks all three inputs, computes each cyclic product from scratch, and compares every entry with a second implementation using point images and successive conjugations. It also checks the first repeat times and the short symmetry relations. There are no external packages or probabilistic steps in verification.

## Prior work

The [original list](https://mathpages.com/home/mwlist.htm) and the [companion note](https://mathpages.com/home/kmath031/kmath031.htm) are the sources for the question and its examples. Searches for the title, the problem wording, the page identifier and variants involving iterated cyclic products, persistence, $A_5$ and $S_5$ did not locate an earlier public solution. This search is not a guarantee of priority.
