# The 25 crossing tiles form a square with exactly four black rim cells

**A pure white boundary is impossible.** If only the common edges have to match, a square exists. Among these squares, the smallest number of black cells on the boundary is **4 out of 56**. By reversing all colors, the largest is 52.

## Source and conventions

In a [May 10, 2024 addition to “Loops Of Zen”-ish solitaire](https://puzzling.stackexchange.com/questions/126645/loops-of-zen-ish-solitaire), Hauke Reddmann asked whether the 25 extra tile types allowing crossings could themselves form a square. His [2021 question](https://puzzling.stackexchange.com/questions/111704/a-math-based-jigsaw) concerned the noncrossing types. The last paragraph of the 2024 post leaves the outer boundary of the extra puzzle implicit, so both readings are considered here.

Each tile is a 3 × 3 black-and-white array with at least one alternating 2 × 2 subarray, i.e. two diagonally opposite black corners and two white corners. A quarter-turn or a reversal of all nine colors preserves the type. Reflections are not an equivalence operation. Use each crossing type exactly once in a 5 × 5 square. Match the three cells along each common side in the same physical order. All 25 tiles are ordinary, including the center and corners. We impose no single-loop condition at crossings.

## Lower bound

The 5 × 5 square has 16 tiles on the outside. A boundary tile can keep all of its exposed cells white only if at least one of its sides is monochromatic before the choice of rotation and color. At most 12 types have such a side.

One way to see this last bound by hand is to turn a monochrome side to the top and make it white. A crossing must then occur between the middle row and the bottom row. If it uses the left two columns, there are 2 alternating patterns and 4 choices for the remaining two cells. The same count holds on the right. Two patterns have crossings on both sides, giving 8 + 8 − 2 = 14 top-white patterns. The tiles `000/001/010` and `000/010/001` each have two white sides and each contributes two different rotations to these 14 patterns. They are distinct classes. The first can have 0 or 4 black corners under color reversal, while the second can have 1 or 3. This leaves at most 12 classes. The exhaustive check below gives exactly 12.

At least 16 − 12 = 4 boundary tiles must therefore expose a black cell. The cells of different tiles are disjoint, even when their edges match, so these are four distinct black cells.

## Witness

The three rows of each tile are written consecutively, from left to right and top to bottom. A 1 means black.

```text
100011001 001101110 100100011 000001110 000100010
001010010 110001010 011100011 110011101 010100110
010001011 010110101 011010101 101010101 110010100
011010001 101001110 101110010 101010001 100010100
001010100 110001000 010101000 001110000 100010000
```

The only black rim cells in the resulting 15 × 15 array are (1,1), (1,6), (1,7) and (15,1), counting rows and columns from one at the top left. This attains the lower bound.

## Reproduce

Run the following command with Python 3 and no extra packages.

```sh
python3 verify.py
```

The verifier generates all 512 possible 3 × 3 patterns, keeps the ones with crossings, and uses the lexicographically least of the rotations and their color reversals as the type identifier. It finds 25 types. Of those, 13 have zero monochrome sides, 10 have one, and two have two. It checks all 25 type identifiers in the witness, all 40 shared edges, and the actual outer cells. No search engine or optimization package is needed to verify the result.
