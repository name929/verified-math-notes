# Sharp black-area bounds for a 7 by 7 jigsaw

[Hauke Reddmann's 2021 problem](https://puzzling.stackexchange.com/questions/111704/a-math-based-jigsaw) counts **the centre and corners**. His [2024 question](https://puzzling.stackexchange.com/questions/126645/loops-of-zen-ish-solitaire) treats the corners as placeholders. Subtract eight from every number below if the four corners are omitted from the area.

| Version | Minimum | Maximum |
|---|---:|---:|
| Match all edges | 146 | 241 |
| Also require one loop | 161 | 228 |

| Minimum | Maximum |
|---|---|
| ![146 black cells](146.svg) | ![241 black cells](241.svg) |
| ![161 black cells with one loop](161.svg) | ![228 black cells with one loop](228.svg) |

## Model

A tile is a binary 3 by 3 matrix without an alternating 2 by 2 submatrix. Rotations and global complementation of a tile give the same class. Reflections are not identified. Enumerating 512 matrices gives 45 classes. Put the class with a single contrasting central cell at the centre of the board. Each of the other 44 classes occurs once. The four extra corner tiles are fixed as in the question, with two black cells each and white inward edges. All ordinary outer edges are white. Across every seam, the two triples must agree cell for cell.

For the single-loop test we ignore the small special patterns. The four witnesses are encoded in [jigsaw.py](jigsaw.py). Both one-loop witnesses pass separate four-neighbour connectivity tests for black and white under **both** conventions of deleting the five special tiles altogether and filling them with their surrounding colour. An admissible configuration with the tiles deleted stays connected after these fills, since the touching edges are monochromatic in the fill colour. For exclusions we use this weaker filled version.

## Necessary conditions and a small dynamic program

For each ordinary tile in a chosen polarity, accumulate these rotation-invariant statistics.

1. Count tiles having a white edge, *except* the pattern `000/101/000` and its rotations. The count $a$ is at least 20. All 20 ordinary outside slots need a white edge. If the exceptional tile is on the outside it has a white inward edge too, requiring an additional, nonexceptional white-edge tile one step inside. There is only one exceptional class.
2. Count tiles with two adjacent white edges. At least eight such tiles are needed for the eight neighbours of corners. Call this count $b$.
3. The total number $w$ of white edges is even. Ordinary seams count twice, the exterior contributes 20, the corners 8 and the centre 0 or 4. The total number $c$ of black corner cells of ordinary tiles is divisible by 4. The four incident cells agree at interior junctions, exterior junctions are white and the centre contributes 0 or 4 black corners.
4. For a single loop, the number $d$ of internal 2 by 2 windows with one black cell minus the number with three is 4. Fill the special tiles as above. Windows crossing seams have repeated rows or columns and contribute zero. With checkerboards excluded, the other counted windows are convex and concave right turns of the black region. Its simple boundary makes one net turn of 360 degrees since the exterior is white and both colours are connected.

Start at zero. Process each class in turn, trying each polarity and retaining the smallest and largest black areas at each state

$$
(\min(a,20),\min(b,8), w\bmod 2,c\bmod 4,d).
$$

The statistics are additive before truncation or reduction, so identical states admit the same future contributions to these bounds. The first four terminal entries must be $(20,8,0,0)$. Without constraining $d$, ordinary areas range between the bounds 137 and 225. With $d=4$ they range between 152 and 213. The special tiles add 9 or 16. The constructions attain all four bounds except 229.

## Ruling out 229

Equality forces ordinary area 213 and a black-edged centre. Trace back **all** prefixes attaining their state maximum. A nonmaximal prefix could be replaced in this relaxed program and would contradict the final maximum. The resulting 92 polarity selections have the following counts.

| Tiles with a white edge | Tiles with exactly three white edges | Selections |
|---:|---:|---:|
|20|2|62|
|20|1|14|
|21|1|16|

In every selection exactly eight tiles have adjacent white edges, so all eight go next to corners. A third white edge there cannot point along the outside row towards the next tile. That tile would also need two adjacent white edges, beyond the eight already used. Thus it points inward, requiring an extra tile with a white edge. This excludes the first two rows.

Rotate the board to place the unique three-white-edge tile just to the right of or below the top left corner. Try both positions. The only inner white-edge tile is now in row 2, column 2. Its two or more white corners and the following parity check force it to have exactly one black corner. In each selection the 21 white-edge tiles together have an odd number of black corners, while the outer 20 contribute an even number by pairwise agreement.

Enumerate the 36 interior junction colours. Four near the corners are white and four at the centre black. Among the remaining 16 along the rim, the black count is half the outer tiles' black-corner sum, either 12 or 13. The other 12 junctions contain seven black ones, by dividing the total black-corner count including the centre by four and subtracting the known contributions. Filter by rotational corner-pattern frequencies separately for outside and inside. Four selections survive with 168 profiles each.

For each profile pick a vacant position with the fewest compatible oriented tiles. Branch over every such choice, remove its class, and enforce the new seams. This exhausts the possibilities because each completion uses exactly one option at the selected position. The full run visits 50,432, 50,432, 24,704 and 24,704 completed leaves respectively. None has both colours connected. The 150,272 leaves are search outcomes, with possible symmetry duplication. They are not a count of distinct puzzles.

## Reproduce

Run from this directory with Python 3.10 or newer, assertions enabled.

```sh
python3 jigsaw.py
python3 exclude.py --full
```

The full mode tests connectivity at every completion. The faster `python3 exclude.py` discards a partial loop closed before all 224 unit interface segments have been used. Since no junction permits branching, such a loop cannot be joined later.

An additional check uses [crosscheck.py](crosscheck.py) with OR-Tools 9.15.6755. It takes the same 16 polarity choices but dispenses with the 672-profile enumeration. Reflecting the entire board permutes the class set, so this check can put the special three-white-edge tile in just one position. Duplicate seam rows and columns are contracted. Each nonroot cell has a same-colour neighbour of strictly lower integer rank. This is equivalent to connectivity by taking shortest-path distances from a designated root for each colour. All 16 instances must return `INFEASIBLE`.
