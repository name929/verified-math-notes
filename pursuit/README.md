# Two thieves beat seven police

**Put one thief on e3. Put the other on any of the remaining 23 dark squares in rows 3 through 8.** Every such pair wins against all eight police setups with perfect play. These 23 pairs are exactly the placements that are both legal and winning against every setup. A convenient example is **c3 and e3**.

This is a computational solution to [Police and Thieves](https://puzzling.stackexchange.com/questions/112394/police-and-thieves), posted by user21820 on October 31, 2021 (UTC). The two programs implement the game separately. They agree on the winner for each possible opening and on the aggregate counts below.

## Board and rules

Use the 32 dark squares of an 8 × 8 board with **a1 at bottom left**. Columns run a through h from left to right, rows 1 through 8 from bottom to top. Mirror the coordinates horizontally if the lower-left square is light on your board.

Police occupy seven of the eight dark squares in rows 1 and 2. The thieves then take two different unoccupied dark squares anywhere. Police move first. Each turn moves one piece one diagonal step to an empty square. Police always go up. Thieves may go up or down. No captures, jumps or passes are allowed. The player unable to move loses. The program does not stop early when a thief gets behind the police.

## Opening results

Each police setup permits 300 unordered thief placements, since 25 squares are empty. The first column names the square left vacant before the thieves choose. The last column is an extra result under a time preference. After choosing to win if possible, the winner prefers a shorter game and the loser a longer one. A ply means a single step by one side. Initial placement costs no plies.

| Police vacancy | Police wins | Thief wins | Optimal plies after that vacancy |
|---|---:|---:|---:|
| a1 | 277 | 23 | 84 |
| c1 | 277 | 23 | 84 |
| e1 | 233 | 67 | 82 |
| g1 | 255 | 45 | 84 |
| b2 | 276 | 24 | 86 |
| d2 | 251 | 49 | 86 |
| f2 | 255 | 45 | 86 |
| h2 | 255 | 45 | 86 |

A police player who wants to delay defeat can leave any row-2 vacancy and force 86 plies. If the aim is to give an opponent as few winning placements as possible, a1 and c1 are best.

## How to play the winning strategy

Compile with a C++17 compiler supporting the GCC bit-count intrinsics, for example GCC or Clang.

```sh
g++ -O3 -std=c++17 solve.cpp -o solve
./solve
```

For a particular turn, pass the side to move (`P` or `T`), all seven police coordinates, then the two thief coordinates. The output marks each legal move as `WIN` or `LOSS` **for the moving side**. Play any `WIN` move. This strategy is a table lookup, with the table regenerated locally on each invocation. It does not claim to be the shortest description of a strategy.

For example, let the police leave a1 empty, the thieves take c3 and e3, and the police move b2 to a3. Then run

```sh
./solve T c1,e1,g1,d2,f2,h2,a3 c3,e3
```

The winning responses are **c3 to b4** and **c3 to d4**. The tempting retreat c3 to b2 loses against correct play. So do the two legal moves by the thief at e3.

## Proof by finite backward induction

Let S be the sum of the seven police row indices **counted from zero**. Because there are four squares per row, the minimum is 3 and the maximum is 46. A police move adds exactly one to S. A thief move preserves S, and two thief moves cannot occur consecutively. Consequently any play has at most 43 police steps and at most 44 thief steps, including arbitrary positions with thieves to move. There is no draw. From an opening, the stronger limit is 86 steps.

Write A(P,T) for the statement that the police can force a win from police set P and thief pair T with police to move, and B(P,T) for the same statement with thieves to move. Applying the legal moves of the game gives

- A(P,T) is true if at least one legal police move P → Q has B(Q,T) true.
- B(P,T) is true if every legal thief move T → U has A(P,U) true.

With no legal moves the first test returns false and the second true, as required. Compute by decreasing S, evaluating all A at a level before its B. Each A uses only higher levels, and each B uses the newly computed A at the same level. This proves the recurrence and the resulting strategy by induction. In particular, whenever B is false, some legal thief move leaves A false. Choosing such a move each time keeps the police from winning until they cannot move.

The exhaustive domain has 3,365,856 police sets, 300 legal thief pairs per set and two choices of side to move. This is **2,019,513,600 states**. They include positions that need not be reachable from an opening. Including them is harmless because the recurrence uses only legal successors. Across the whole domain the number of police wins is 101,508,449 with police to move and 53,991,138 with thieves to move.

For the opening, a thief pair legal for every possible police setup must lie entirely in rows 3 through 8. For each of the 276 such pairs the programs test all eight vacancies. The common winning set for thieves consists precisely of pairs containing e3. Even if placement order were reversed with the thieves required to avoid both bottom rows, they could still force a win.

## Two implementations

### Bit-parallel recurrence in solve.cpp

Index squares from 0 to 31, increasing by row and then column. The police set is a 32-bit integer. Every legal upward police move increases this integer, so decreasing mask order is another valid order for backward induction. The program enumerates masks with exactly seven bits and checks their ranks as it constructs the table.

For a fixed P, A and B are symmetric Boolean matrices indexed by thief locations i and j. Diagonal entries and entries involving an occupied square are always zero. A row fits in one 32-bit word. To obtain A, take the bitwise union of B over police moves that ignore the thieves for a moment. If a police destination is occupied by a thief, the corresponding entry of that successor's B is already invalid and zero. Finally discard pairs invalid at P itself.

To obtain B, fix i and start with all possible partners j. For each neighboring square k free of police, keep j if A at (k,j) holds **or j equals k**. The second option skips the illegal move onto the other thief. Call the retained set M(i). Then B at (i,j) holds exactly when j belongs to M(i) and i belongs to M(j). This handles both thieves and every legal move. The main B table uses 430,829,568 bytes, with additional memory for indices and masks.

### Independent scalar recurrence in duration.cpp

```sh
g++ -O3 -std=c++17 duration.cpp -o duration
./duration
```

This version recursively generates police subsets as seven sorted square numbers, ranks them with binomial coefficients, and groups them by S. It retains only two consecutive layers. It enumerates each pair and each legal move explicitly, with no matrix shortcuts.

For the side to move, define its score as positive for a win and negative for a loss, with absolute value 100 minus the remaining plies. The bound of 87 ensures a valid score is never zero. A terminal position has score −100. From a child with score s, the parent's move gets score −s−1 if s is negative, and 1−s if s is positive. The side to move takes the maximum. Thus wins always outrank losses, the winner moves as quickly as possible, and the loser delays. For each setup the thieves choose the smallest police score. The police choose the largest of these eight minima. The value is −14, which means a thief win in 86 plies.

Both programs check the aggregate results and the 23 universal pairs after computing them. They do not use those expected values to prune the search.

## Related work

Dino Biel's December 2018 graduate project [Machine Learning with Fox and Hounds, section 7.2](https://dinobiel.com/files/Machine-Learning-with-Fox-and-Hounds-Thesis--master/Biel-Dino-thesis-2019.pdf#page=50) mentions a possible two-fox, seven-hound extension as future work. That brief suggestion does not specify this opening rule. The analysis above uses the exact setup described in the 2021 question.
