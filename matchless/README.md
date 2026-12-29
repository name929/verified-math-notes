# How often is a matching board stuck from the start?

[HappyEngineer asked this question on Mathematics Stack Exchange on May 12, 2013 (UTC)](https://math.stackexchange.com/questions/389829/given-4-tile-types-what-are-the-chances-that-there-are-no-sets-of-3-in-a-6x6-ar).

**Four tile types on a 6 × 6 board** give a probability of no match of

$$
\frac{781301238794304}{4^{36}}
=\frac{12207831856161}{73786976294838206464}
\approx 1.65446972747\times10^{-7}.
$$

That is about one in 6.04 million independent boards.

**On an 8 × 8 board, four is the largest number of types** keeping the same probability strictly below one in a billion. Five gives about 1.522 in a billion. The argument below excludes all larger palettes without assuming that the probability increases with palette size.

## Model

Each cell is independently uniform among q labeled tile types. Two distinct cells are neighbors when they touch at a corner or along a side. A match is a path of at least three distinct cells of the same type. Turns are allowed, consistent with the five A's in the original example. In row-column coordinates, (3,5), (2,4), (3,3), (4,4), (5,3) form such a path.

A board has no match exactly when **each cell has at most one neighbor of its own type**. A cell with two such neighbors gives the middle of a three-cell path. Conversely the second cell of any matching path has two such neighbors.

These probabilities describe a freshly generated board. Clearing and replacing tiles during play can change the distribution. To detect a dead end during play, scan each occupied cell for two equal neighbors. The scan takes at most eight comparisons per cell and does not require a probability estimate.

## Reproduce

Use C++17 and Python 3.8 or later. No third-party dependencies are required.

```sh
g++ -O3 -std=c++17 rows.cpp -o rows
./rows > counts.txt
python3 check.py counts.txt
```

The first program performs the exact counts below. The second checks them against recorded counts, independently recounts the 6 × 6 example cell by cell, tests its own method on small boards by direct enumeration, and proves the strict threshold comparisons for every palette size. Approximate decimals are for display only.

| Size | q | Boards with no match | Probability, approximately |
|---|---:|---:|---:|
| 6 × 6 | 4 | 781301238794304 | 1.65447 × 10⁻⁷ |
| 8 × 8 | 1 | 0 | 0 |
| 8 × 8 | 2 | 0 | 0 |
| 8 × 8 | 3 | 24744 | 7.20625 × 10⁻²⁷ |
| 8 × 8 | 4 | 8784197795627124418672056 | 2.58144 × 10⁻¹⁴ |
| 8 × 8 | 5 | 824862890686496064804687949689252360 | 1.52160 × 10⁻⁹ |

## Exact row recurrence

After any number of whole rows, record the last row R and a bit mask M. Set bit j precisely when cell j of R already has one equal neighbor. Earlier rows will never meet a new cell again, so the state is sufficient.

For a candidate next row S, temporarily consider just R and S. Discard S if a cell of S has two equal neighbors, if a cell of R gains two equal neighbors in S, or if any new pair touches an already paired cell in R. Otherwise the new mask on S consists of the cells paired horizontally or with R. Summing the weights of all accepted transitions counts each legal board once, since deleting its last row recovers its unique predecessor.

The implementation uses three shortcuts.

1. Relabel each row by order of first appearance. If its first k labels have already been used, the next previously unseen label represents q − k choices. For the first row this gives the falling factorial for the number of distinct labels. When extending R, start with all its labels already named. After S is complete, normalize S separately. This is exact because a permutation of the palette preserves every equality test.
2. For each candidate S, let D be the subset of cells of R with equal neighbors in S. Reject multiple hits or conflicts with a horizontal pair in R during generation. Among valid histories for R, the remaining test is that M and D are disjoint. Precompute the sum of the weights of all masks contained in each mask X by adding, for each bit in turn, the value with that bit removed into the value with that bit present. By induction each processed bit may independently be kept or dropped. Looking up the complement of D now sums exactly the eligible histories.
3. The implementation accepts widths 1 through 8, up to 64 cells, and 1 through 6 types. It uses four base-10¹⁵ limbs for nonnegative integers. Counts are bounded by 6⁶⁴, below 10⁶⁰. The largest relabeling multiplier is at most 6! = 720, so each limb update fits in 64 bits. Any carry out of the fourth limb is an error.

## Excluding every q from 6 through 12

Count only boards in which **no equal neighbors cross a boundary between horizontal strips**. This restriction gives a lower bound on the number with no match. Use two strips of height four for q = 6 and four strips of height two for each q from 7 to 12. Each strip is eight columns wide.

In the first strip no color is excluded from the top cell of a column. In a later strip the previous strip forbids at most two colors in an end column and three elsewhere. All other cells of the new column are unaffected by the previous strip.

To obtain a uniform lower bound, work left to right in one strip. The state records the previous column's colors and which of its cells already have an equal neighbor. For each possible top color a, try every assignment to the remaining cells of the column. Update neighbor counts vertically within the column and across the gap to the preceding column, including diagonals. Reject counts above one. For each valid assignment add the recursively computed lower bound on the number of completions. Call this sum F(a). With no columns left there is exactly one completion.

At least m top colors are available, with m equal to q in the first strip and q − 2 or q − 3 in later strips. The sum of the m smallest F(a) is a lower bound for **any** available list of at least that size, since all entries are nonnegative. This proves the bound by induction on columns remaining. The bound is unchanged by relabeling the previous column because permuting colors only permutes these scores.

If the first strip has A possibilities and every later strip has at least B for every preceding choice, s strips give at least A times B raised to the power s − 1. The Python script checks the integer inequality $10^9 A B^{s-1} > q^{64}$ for every row below.

| q | Height | A | B |
|---:|---:|---:|---:|
| 6 | 4 | 21014470684480585275000 | 23593523036217110620 |
| 7 | 2 | 10540374000912 | 84779876925 |
| 8 | 2 | 114567346127864 | 2388023531058 |
| 9 | 2 | 898176275576064 | 34908165872573 |
| 10 | 2 | 5505968468042010 | 333412943920200 |
| 11 | 2 | 27850256935901840 | 2353580376394149 |
| 12 | 2 | 120700423790670372 | 13234383024154550 |

## Excluding every q at least 13

Require all neighboring cells to differ, which is sufficient for no match. In row-major order, the first cell has no preceding neighbors. Seven more cells in the first row have one each. The next seven rows each contain one cell with two preceding neighbors, one with three and six with four. A cell with d preceding neighbors therefore has at least q − d available colors.

This gives the lower bound

$$
(1-1/q)^7 (1-2/q)^7 (1-3/q)^7 (1-4/q)^{42}.
$$

Each factor increases for q at least 13. Already at 13 the product exceeds 5.54 × 10⁻⁹. Together with the preceding calculations this proves the maximum is four.

## General rectangular boards

The Python function `count(width, height, q)` is an arbitrary-precision reference implementation for any positive dimensions and palette size. For example, run `python3 check.py --count 6 6 4`. The function returns the numerator over $q^{WH}$. Its state is the most recent W + 1 cells in row-major order, after transposing to make W the smaller dimension. Each cell carries its color and a flag for having an equal neighbor. The only previously seen neighbors of a new cell lie one, W − 1, W or W + 1 steps back, subject to boundaries. All earlier cells can be forgotten. Reject two equal neighbors or one already paired equal neighbor, mark both ends of a new pair, drop the oldest cell, and normalize color names. Reintroducing any color absent from the retained state has the same effect, so all these choices form one transition with multiplicity q minus the number of retained colors.

The function `below_threshold` returns every qualifying positive palette size for a rational threshold strictly between zero and one. There is a finite stopping rule. Let C be the sum over cells of the number of unordered pairs of their neighbors. Each such pair and its center are monochromatic with probability $1/q^2$. The union bound gives

$$
\Pr(\text{no match}) \ge 1-C/q^2.
$$

For threshold t, test only positive integers q with $q^2<C/(1-t)$. All remaining palette sizes are excluded at once. Both generic routines can use substantial time and memory as width grows. The row and strip calculations above avoid running the generic search over all palette sizes for the requested 8 × 8 case.

## Search scope

The [original post](https://math.stackexchange.com/questions/389829/) had comments about sampling and gameplay and no posted answer when checked. Searches for the title, the problem number, the exact counts, and related terminology including defective colorings of king graphs turned up no earlier public solution to both questions. This does not establish priority.
