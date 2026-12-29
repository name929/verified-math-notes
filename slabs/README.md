# No cube from seven or eight consecutive slabs

In [Erich Friedman's December 2001 problem](https://erich-friedman.github.io/mathmagic/1201.html) a slab of index $k$ is a box with sides $k,ik,jk$ for positive integers $i,j$, in any orientation. We must use one slab of each index $1,\ldots,n$. The [open problem, no. 6](https://erich-friedman.github.io/mathmagic/unsolved.html) asks which cubes this permits. [Vamshi Jandhyala's 2026 preprint](https://vamshij.com/research/math-magic-problems/) treats $n\le6$ and gives a volume bound. The [text, section on slab cubes](https://github.com/jvvk/mathematics/blob/main/math-magic-problems/paper/paper.tex) identifies the seven-slab search as a further case.

**Result.** Neither $n=7$ nor $n=8$ admits a cube of any side length. The only pairs $(n,s)$ for $1\le n\le8$ are $(1,1)$ and $(3,6)$. This does not settle whether infinitely many $n$ work.

## Geometry and bounds

Use the usual coordinate-grid model for the boxes. In fact the following reduction also permits arbitrary rigid placements of finitely many rectangular boxes. Initially the floor is a square. At the lowest level of the remaining space, take a thin horizontal layer, avoiding every higher face of a previously removed box. Its footprint is a union of rectilinear polygons. In the limit at that level, the boxes contacting it by faces tile this footprint with rectangles. Boxes contacting by a vertex or an edge have zero area there. The finite union of the face rectangles is closed, so it covers the entire interior, including any limiting contact points in that interior. Each face-contact box extends vertically above its full rectangle for a positive height. Thus for sufficiently small positive height the layer is already full, excluding any extra edge- or vertex-contact box starting at this level.

Each rectangle in this floor tiling is axis-aligned. A generic horizontal or vertical line through its interior, avoiding vertices and collinear edges, traces a chain of rectangles from the outer boundary to it, crossing shared edges of positive length. The first rectangle is aligned with the boundary and each next one inherits its orientation. Remove the boxes in this batch and repeat. The remaining space has rectilinear horizontal layers by induction. Finally, a generic axis-parallel line through a given box crosses full integer lengths of boxes, starting at the cube boundary. It gives integer face coordinates and an integer cube side $s$.

Set $T=n(n+1)/2$. Every index $k$ contributes between $k^3$ and $ks^2$ volume. Hence

$$
T^2=\sum_{k=1}^n k^3\le s^3\le T s^2.
$$

We must check every integer $10\le s\le28$ for seven slabs and $11\le s\le36$ for eight. Each dimension is a positive multiple of $k$ at most $s$ and at least one is exactly $k$.

## Exhaustive search A · [boxes.cpp](boxes.cpp)

Take the lexicographically first unfilled unit cell $p$. In a completion its slab must start at $p$ because every other cell of a box has some lexicographically smaller cell in the same box. Try every unused index and every oriented dimension triple at that origin, rejecting overlap and overflow. At the very first step one may sort the dimensions by permuting the axes of the whole cube. Every placement removes one index. A nonoverlapping leaf of total volume $s^3$ fills the cube. These tests and the following necessary conditions preserve every feasible completion.

* **Volume.** Tabulate all possible volume sums for each subset of remaining indices. Start with $\{0\}$ for the empty set and add each allowed volume of the next slab in turn.
* **Section areas.** At a fixed unit slice normal to an axis, an unused slab contributes zero or the product of two positive multiples of its index. A second subset sum table gives the corresponding necessary condition on the uncovered area in each section. Ignoring compatibility across slices is a relaxation.
* **Three rays.** On each positive coordinate ray from $p$, stop at the first placed box or the wall. Subtract the proposed box length. Each residual segment has to be tiled by full lengths of unused slabs. The sets of indices on these three segments are disjoint. A rectangular box meeting two rays would also contain their common origin $p$. For each length tabulate possible index sets by adding one previously unused index with any allowed length. Inclusion-minimal sets suffice, since replacing a support by a subset preserves disjointness and availability. This holds at intermediate steps too, since every later index unused by the larger support is unused by its subset.

For $n=7$ the program visits **1,017,484** recursive nodes in all. For $n=8$ it visits **244,707,882**, including **162,067,660** at $s=24$. None closes a tiling. These counts are diagnostic, not counts of distinct geometric packings.

## Exhaustive search B · [skyline.cpp](skyline.cpp)

Represent the filling by the occupied height of each vertical unit column. Work at the global lowest empty level. Choose a free cell there whose neighbours in the two negative horizontal directions are blocked or outside the square. Such a cell exists by lexicographic minimization. Its covering slab must start at this cell in all three coordinates and its full footprint must be at exactly this height. Try every unused slab and every fitting footprint and height. Raising those columns preserves the height representation and the argument iterates to completion.

This implementation uses its own dimension generation and volume table. Each unfilled vertical column and each initial run of free cells from a chosen corner at the current level must be tileable by complete slab lengths from the remaining indices. The same is true of their residual segments after a placement. Test these lengths separately by subset sums. The second search uses neither the first program's slice-area test nor its disjoint-support test.

Both programs recover $1^3$ and the three full layers of thicknesses 1, 2 and 3 in $6^3$. The [per-side results](results.csv) show every side in the volume range, including negative controls.

## A shorter certificate for the costliest side

There is also a separate argument for $s=24$, for either seven or eight slabs. It only enumerates dimension triples of four odd-index slabs. See [side24.py](side24.py).

Work modulo 211. The integer 2 has multiplicative order 210, directly checked. For a chosen $k\in\{3,5,7\}$ assign to the axes a permutation of the three primes from $\{2,3,5,7\}\setminus\{k\}$. For the prime $q$ on an axis use the weight $r=2^{210/q}$. Give cell $(x,y,z)$ the product $r_1^x r_2^y r_3^z$.

The cube's weighted sum is zero, since one axis has order two and length 24. Every slab except indices 1 and $k$ also has zero sum because some assigned prime divides all its dimensions. The two remaining sums must cancel. The same is true with all weights inverted. Multiplying each slab sum by its inverse-weight counterpart cancels translation. Clearing the same nonzero geometric-series denominators on both sides gives equality of the following quantities for the two slabs as a function of their oriented dimensions $d$.

$$
\prod_{i=1}^3(1-r_i^{d_i})(1-r_i^{-d_i})\pmod {211}.
$$

For each of the three partner indices compare all six permutations of the orders. Sorting only the dimensions of slab 1 by a global axis permutation leaves exactly these two possibilities.

| Index 1 | Index 3 | Index 5 | Index 7 |
|---|---|---|---|
|1 × 4 × 4|3 × 24 × 24|5 × 10 × 10|7 × 14 × 14|
|1 × 10 × 21|21 × 3 × 21|20 × 10 × 5|21 × 7 × 21|

In the first row, give the cells weight $(-1)^x$. Even-index slabs and the cube sum to zero. The other contributions have magnitudes 16, 576, 100 and 196. No signs can cancel 576. In the second row the four odd volumes sum to 5620, which is 4 modulo 8. The cube and all remaining slab volumes are divisible by 8. Both rows are impossible.

## Reproduction

From this directory with Python 3.10+ and GCC supporting C++17, run

```sh
python3 side24.py
g++ -std=c++17 -O3 boxes.cpp -o boxes
g++ -std=c++17 -O3 skyline.cpp -o skyline
for n in 1 2 3 4 5 6 7 8
do
  ./boxes "$n"
  ./skyline "$n"
done
```

Each program prints the index count, cube side, nodes visited and YES or NO. The skyline program also tests sides below the volume lower bound. Full runs can take several minutes. For a quicker check of the difficult side use `python3 side24.py`.
