# Distinct meals and neighboring pairs at a circular table

[Stephen Shea's question on MathOverflow, 4 April 2018](https://mathoverflow.net/questions/296999/counting-arrangements-around-a-table-with-constraints) asks for the fewest meal types needed at a table of $n\ge3$ guests. Two guests served the same meal must see different unordered pairs of meals on their left and right.

This is the recognition number of a cycle. M. J. Dorfling and S. Dorfling determined it in [Recognizable Colorings of Cycles and Trees, Theorem 2, pp. 82–86 (2012)](https://bibliotekanauki.pl/articles/743661.pdf). The construction below gives a direct way to implement their Euler circuit approach. A final counting argument characterizes all possible sets of missing triples at maximum capacity.

## Result

For $m\ge3$, put

$$
M(m)=\frac{m^2(m+1)}2-
\begin{cases}
0 & m\text{ odd},\\
m & m\text{ even}.
\end{cases}
$$

The answer is the least integer $m\ge3$ with $M(m)\ge n$. Thus 3 meals suffice up to 18 guests, 4 up to 36, and 5 up to 75. In particular, **40 guests require 5 meals**.

## Why the parity correction is necessary

Call the signature of a seat $(b;\{a,c\})$, where $b$ is its meal and the two other entries are the neighboring meals in either order. We count multiplicity, which loses no information even if the original pair is given as a set. A singleton always means two equal neighbors.

Two meals cannot handle $n\ge3$. In any nonconstant binary seating a maximal run of length at least two has endpoints with the same signature. If all runs have length one, a repeated color necessarily has the same two neighbors at each occurrence. Constant seatings fail as well.

For $m$ meals the universe of signatures has size $m\binom{m+1}{2}$. Fix a meal $b$ and count the occurrences of $b$ among neighbors of seats with central meal $b$. In the universe the count is $2+(m-1)=m+1$. In a circular seating each edge with two $b$ endpoints contributes twice and all other edges contribute zero. If $m$ is even, at least one signature centered at $b$ is missing. Summing over centers proves the upper bound.

## Realizing all lengths

Represent a cyclic word by a directed closed walk on ordered pairs. Three consecutive letters $a,b,c$ give the arc $(a,b)\to(b,c)$. Conversely, reading the first letter of each pair along a closed walk gives a cyclic word with exactly those arcs. Two closed walks sharing a vertex may be joined at it, preserving all arcs. A reversal preserves every signature. Consequently words sharing an unordered adjacent pair can be joined, reversing one if necessary. Auxiliary cycles of lengths 1 and 2 are interpreted periodically.

Use a graph $H$ on the meal labels. For odd $m$ take the complete graph. For even $m$ delete a perfect matching from the complete graph. The graph is connected and all degrees are even. Read the vertices on an Euler circuit cyclically, once per traversed edge, and double each letter. In the resulting word each edge $ab$ contributes exactly

$$
(a;\{a,b\}),\qquad (b;\{a,b\}).
$$

No signature repeats. This base has length $B=m(m-1)$ for odd $m$ or $B=m(m-2)$ for even $m$. It contains each pair $aa$ and every unordered pair from $H$.

Add these words at most once each, in three stages.

1. For each unordered triple of distinct labels add the cyclic word $abc$. Each triple contains an edge of $H$, so it can be joined. These words contribute all signatures with three distinct labels.
2. For each unordered pair of distinct labels add the cyclic word $ab$. Every pair is now present, because it belongs to some triple. Its signatures are $(a;\{b,b\})$ and $(b;\{a,a\})$.
3. For each label add the length-one word $a$, giving $(a;\{a,a\})$.

All the listed signature families are disjoint. At completion the only omissions come from the deleted matching in the base, so the length is $M(m)$.

Before the last stage the possible prefix lengths of this construction begin at $B$, end at $M(m)-m$, and have consecutive gaps at most 3. Each prefix can immediately be supplemented by any number of the $m$ length-one words, since each pair $aa$ was present from the start. This fills every integer in $[B,M(m)]$.

For $m=3$, the lengths below $B=6$ are obtained from $abc$, $aabc$ and $abcab$. For $m\ge4$ the intervals overlap, since $M(m-1)-B=m((m-2)^2+1)/2$ for even $m$, and $(m-1)(m^2-3m-2)/2$ for odd $m$. Both are nonnegative in the applicable range. This completes the proof.

## What must be missing at maximum capacity?

For even $m$ and length $M(m)$ exactly one signature is missing at each center $b$, and the parity argument forces it to have the form $(b;\{b,f(b)\})$ with $f(b)\ne b$. For distinct $a,b$ the number of neighbors colored $a$ at centers $b$ must equal the number of neighbors colored $b$ at centers $a$. Each is the number of edges between the colors. The same symmetry holds in the full universe. Subtracting shows that $f(b)=a$ exactly when $f(a)=b$. Thus the omissions always form a perfect matching, and the construction realizes every matching by relabeling. In either parity each meal occurs equally often at maximum capacity.

## Verification and related work

[table.py](table.py) uses only the Python standard library. Run `python3 table.py 40` to generate and verify an assignment, or `python3 table.py` to test all sizes from 3 to 500 and selected capacity boundaries through 4,181 seats. Each generated seating is checked directly from its cyclic neighbors.

Burris, Motta and Shipman's [An Unoriented Variation on de Bruijn Sequences, Theorem 4.3](https://arxiv.org/abs/1608.08480) addresses the related problem of covering all words up to reversal in a linear sequence. Here every seat is part of a cycle, and repetitions of a signature are forbidden.
