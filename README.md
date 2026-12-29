# 数学与棋盘问题题解 · Verified math notes

这里收录 16 组公开问题的解答、构造与精确计算。每篇都列出原题、适用条件和证明。

## 四道老问题的完整解答

| 提出年份 | 原题与题解 | 结果 | 复核方式 |
|---|---|---|---|
| 1995 | [置换循环最终都会变成恒等置换吗？](loops/README.md) | 不会。把五个符号的 120 种排列各用一次排成一圈，第 16 轮与第 4 轮逐项相同，之后永远循环。 | 两种算法逐项验证。另给出两个 60 元素的反例，分别覆盖两种起点顺序。 |
| 2012 | [有多少个下标集合满足全部限制？](index-sets/README.md) | 给出任意正整数 $n$ 的精确计数方法，并证明合格比例趋向 $1/2$。 | 解析证明与小规模独立穷举 |
| 2013 | [消除游戏开局就无解的概率有多大？](matchless/README.md) | 四色 6×6 棋盘约每 604 万局出现一次。8×8 棋盘要把概率压到十亿分之一以下，最多用 4 种颜色。 | 精确计数，用整数不等式排除所有更大的颜色数 |
| 2016 | [一刀切开正三角形，不能翻面时能否用一块盖住另一块？](triangle-cut/README.md) | 给出判定条件和精确概率，约为 72.0578%。 | 逐角度证明与有理数误差界，核实小数点后 30 位 |

截至 2026 年 12 月 30 日，按原题、等价表述与具体结果检索，未找到这四道题已有的公开完整解答。公开检索无法排除遗漏。本文不主张全球首证，也未经同行评议。下面两批早期笔记还包括已知结果的独立推导和限定范围的计算，各篇分别说明了范围与出处。

## 另外七组题解

| 题目 | 已证明的结论 | 核查方式 |
|---|---|---|
| [长方体拼立方体 · 2001](slabs/README.md) | 使用 1 至 7 或 1 至 8 号板块各一块，任何边长都拼不成立方体。更大规模另论。 | 两种独立穷举，另附边长 24 的短证明 |
| [七警追两贼 · 2021](pursuit/README.md) | 盗贼有 23 种对所有警察开局都有效的摆法。双方按胜者求快、败者拖延的目标下棋，最优局长为 86 个单步。 | 两套逆向推演，覆盖约 20.2 亿个状态 |
| [系数排列与实根 · 2018](roots/README.md) | 1 至 11 的排列中恰有 168,984 种达到最多 4 个实根。1 至 12 时有 24,718 种达到最多 5 个，均计重数。 | 整数 Sturm 链与另一套区间分裂复核 |
| [数字积循环 · 2019](digits/README.md) | 乘数上限分别为 11、12、13 时，最大可返回数为 139,968、139,968、1,886,976。 | 两种候选集与可达性算法 |
| [多边形面积 · 2022](polygon/README.md) | 证明原不等式，给出偶数边情形的最佳系数，并推导等角五边形恒等式。 | 傅里叶证明和等号构造 |
| [25 块交叉拼图 · 2024](crossings/README.md) | 所有接缝都能对齐。全白外沿不可能，外沿黑格最少 4 个、最多 52 个。 | 组合下界和可逐格验证的拼法 |
| [圆桌分餐 · 2018](table/README.md) | 任意人数的最少餐品种数和构造。40 人需要 5 种。 | 注明 2012 年已有定理，另附构造程序 |

## 最初五组题解

| 题目 | 结论或范围 |
|---|---|
| [黑白拼图 · 2021](jigsaw/README.md) | 计入四角和中心，普通版最少 146、最多 241 格，单环版最少 161、最多 228 格。 |
| [相邻整数的素因子指数 · 2018](prime-signatures/README.md) | 六组指定指数均无解。另证立方加一恰含两个不同素因子时，至少一个指数为 1。 |
| [OEIS A142243 与 A243585](recurrences/README.md) | 修正递推已有先例。证明统一平移的唯一性与递推跨度、次数的精确下界。 |
| [自适应赛程 · 2020](ranking/README.md) | 假设强者每场独立以 2/3 概率取胜。四人算至 31 场，五人选定场次算至 20 场。 |
| [相邻项比值 · 2020](ratios/README.md) | 用经典的路径图谱方法分别求出两种首项写法的最优值。 |

## Reproducing the results

Each linked note includes its problem source, proof and scope. English and Chinese notes are included. Computational results are exact within the stated domains. Diagnostic tests for analytic proofs are supplemental. No priority or peer-review claim is implied.

To run only the four studies above, use `python3 verify.py --studies`. This command needs Python 3.10 or newer and a C++17 compiler named `g++`. It compiles the board counter in a temporary directory.

For a short offline check of the collection, run the following from the repository root with Python 3.10 or newer. Keep assertions enabled.

```sh
python3 verify.py
```

For the complete computational runs use `python3 verify.py --full`. This needs a C++17 compiler named `g++` and SymPy 1.14.0. The full runs are sequential, can take tens of minutes and require several GB of memory. For an additional jigsaw feasibility check, install OR-Tools 9.15.6755 and add `--ortools`. Each directory also supports separate checks without running the rest of the collection.

The quick check verifies witnesses, small examples and several identities. It skips the large enumerations. The mathematical arguments, including the nonexistence and minimality proofs, are in the linked notes.

## Two sharp one-loop examples

| 161 black cells | 228 black cells |
|---|---|
| ![Minimum single-loop board](jigsaw/161.svg) | ![Maximum single-loop board](jigsaw/228.svg) |
