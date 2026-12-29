# Adaptive tournaments with a fixed number of games

[Erich Friedman, February 2020](https://erich-friedman.github.io/mathmagic/0220.html) asks how to rank players by choosing pairwise games. His public tables go through 18 games. [Vamshi Jandhyala's preprint](https://vamshij.com/research/math-magic-problems/) and its [tournament section](https://github.com/jvvk/mathematics/blob/main/math-magic-problems/paper/paper.tex) use an exact adaptive optimization for smaller cases. We use net pairwise wins and relabeling to calculate additional entries. The results are finite optima for the model below.

The complete computed data are in [tournaments.csv](tournaments.csv). For instance four players with 31 games give full-order probability $993312715833344/1853020188851841$. For five players with 19 games the probability is $545988608/3486784401$. For five players with 20 games the optimal full ranking probability is $2891915264/17433922005$, and the optimal winner probability is $248670656/387420489$. The latter run memoizes 56,151,211 states, including the number of games remaining.

## Recursion

Assume a uniformly random strict ranking $\pi$ of $K$ players. Conditional on that ranking, in each of $N$ games the stronger of the selected pair wins independently with probability $2/3$. Repeated pairings are allowed. The choice of opponents may use every previous outcome. Full ranking and winner identification are separate optimization objectives.

At any point let $d_{ij}$ count the net wins of $i$ over $j$ so $d_{ji}=-d_{ij}$. At a terminal history the number of results consistent with $\pi$ is

$$
h_\pi=\frac{N+\sum_{a<b}d_{\pi_a\pi_b}}{2}.
$$

The probability of that particular history conditional on $\pi$ is $2^{h_\pi}/3^N$. Thus with the common denominator $K!3^N$ removed the terminal scores are

$$
F_0(d)=\max_\pi 2^{h_\pi},
\qquad
T_0(d)=\max_i\sum_{\pi:\pi_1=i} 2^{h_\pi}.
$$

For either score $V$, with $t$ games left,

$$
V_t(d)=\max_{i<j}\left[V_{t-1}(d+E_{ij})+V_{t-1}(d-E_{ij})\right],
$$

where $E_{ij}$ increases $d_{ij}$ by one and decreases $d_{ji}$ by one. For a fixed next pairing the two outcomes are mutually exclusive. Their continuations can be chosen separately. Summing absolute leaf weights already incorporates the outcome probabilities. Induction in $t$ proves optimality against all adaptive strategies, since any first pairing is represented and randomization can only average the values. Divide $V_N(0)$ by the common denominator.

## Exact implementation and checks

At each depth [rank.cpp](rank.cpp) sorts players by their net scores with absolute-margin sums as a second key, then enumerates all reorderings of tied groups, minimizing the packed upper triangle. A relabeling bijects rankings, legal moves and histories while preserving both scores. Matching keys identify relabeled copies, since each margin lies between −31 and 31 and the encoding uses six bits per margin, ten margins at most. A shift by 31 keeps all fields nonnegative. For a fixed history, the total of all feasible continuation weights is at most $K!3^N$, bounding all scores including intermediate sums. With $K\le4,N\le31$ or $K=5,N\le20$ this fits in an unsigned 64-bit integer. Each invocation uses a fresh cache.

From this directory with GCC and Python 3.10+ run

```sh
python3 check.py
g++ -O3 -std=c++17 rank.cpp -o rank
./rank 4 31
./rank 5 19
```

[check.py](check.py) independently tracks one likelihood per ranking without relabeling. It compares both optima on all 21 cases with 3 players through 8 games, 4 through 6 and 5 through 4. Large entries are computed by the exact C++ recursion. The independent small-instance check is not a second full-size calculation.

To recompute the entire table in Bash, run the following after compilation. The largest cases need several gigabytes of memory and can take minutes.

```sh
for n in $(seq 0 31)
do
  ./rank 4 "$n"
done
for n in 12 15 18 19 20
do
  ./rank 5 "$n"
done
```

For an interactive schedule, append 1 for ranking or 2 for the winner, e.g. `./rank 4 8 2`. At each prompt enter 0 if the first named player won or 1 if the second won. Ties between optimal actions use the first pair in enumeration order.
