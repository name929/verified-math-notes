# Verified math notes · 数学与棋盘问题题解

这里收录 12 组公开问题的独立解答、构造与可复算的精确结果。每篇都附有原题链接、适用条件和证明。部分题目已有解，文中给出相应出处。没有对全球首证或同行评议作出声明。

**先看一个结果**　[七警追两贼](pursuit/README.md) 中，盗贼固定站在 **c3 和 e3**，无论七名警察怎样选择起始位置，盗贼都有必胜策略。两套程序逐一核对了 2,400 个开局。要查下一步怎么走，可运行该目录下的策略程序。

## 本轮研究的七组问题

| 题目 | 已证明的结论 | 核查方式 |
|---|---|---|
| [长方体拼立方体 · 2001](slabs/README.md) | 使用 1 至 7 或 1 至 8 号板块各一块，任何边长都拼不成立方体。更大规模另论。 | 两种独立穷举，另附边长 24 的短证明 |
| [七警追两贼 · 2021](pursuit/README.md) | 盗贼有 23 种对所有警察开局都有效的摆法。双方按胜者求快、败者拖延的目标下棋，最优局长为 86 个单步。 | 两套逆向推演，覆盖约 20.2 亿个状态 |
| [系数排列与实根 · 2018](roots/README.md) | 1 至 11 的排列中恰有 168,984 种达到最多 4 个实根。1 至 12 时有 24,718 种达到最多 5 个，均计重数。 | 整数 Sturm 链与另一套区间分裂复核 |
| [数字积循环 · 2019](digits/README.md) | 乘数上限分别为 11、12、13 时，最大可返回数为 139,968、139,968、1,886,976。 | 两种候选集与可达性算法 |
| [多边形面积 · 2022](polygon/README.md) | 证明原不等式，给出偶数边情形的最佳系数，并推导等角五边形恒等式。 | 傅里叶证明和等号构造 |
| [25 块交叉拼图 · 2024](crossings/README.md) | 所有接缝都能对齐。全白外沿不可能，外沿黑格最少 4 个、最多 52 个。 | 组合下界和可逐格验证的拼法 |
| [圆桌分餐 · 2018](table/README.md) | 任意人数的最少餐品种数和构造。40 人需要 5 种。 | 注明 2012 年已有定理，另附构造程序 |

## 前一轮的五组问题

| 题目 | 结论或范围 |
|---|---|
| [黑白拼图 · 2021](jigsaw/README.md) | 计入四角和中心，普通版最少 146、最多 241 格，单环版最少 161、最多 228 格。 |
| [相邻整数的素因子指数 · 2018](prime-signatures/README.md) | 六组指定指数均无解。另证立方加一恰含两个不同素因子时，至少一个指数为 1。 |
| [OEIS A142243 与 A243585](recurrences/README.md) | 修正递推已有先例。证明统一平移的唯一性与递推跨度、次数的精确下界。 |
| [自适应赛程 · 2020](ranking/README.md) | 假设强者每场独立以 2/3 概率取胜。四人算至 31 场，五人选定场次算至 20 场。 |
| [相邻项比值 · 2020](ratios/README.md) | 用经典的路径图谱方法分别求出两种首项写法的最优值。 |

## Reproducing the results

Each linked note includes its problem source, proof and scope. English and Chinese notes are included. Computational results are exact within the stated domains. Diagnostic tests for analytic proofs are supplemental. No priority or peer-review claim is implied.

For a short offline check, run the following from the repository root with Python 3.10 or newer. Keep assertions enabled.

```sh
python3 verify.py
```

For the complete computational runs use `python3 verify.py --full`. This needs a C++17 compiler named `g++` and SymPy 1.14.0. The full runs are sequential, can take tens of minutes and require several GB of memory. For an additional jigsaw feasibility check, install OR-Tools 9.15.6755 and add `--ortools`. Each directory also supports separate checks without running the rest of the collection.

The quick check verifies witnesses, small examples and several identities. It skips the large enumerations. The mathematical arguments, including the nonexistence and minimality proofs, are in the linked notes.

## Two sharp one-loop examples

| 161 black cells | 228 black cells |
|---|---|
| ![Minimum single-loop board](jigsaw/161.svg) | ![Maximum single-loop board](jigsaw/228.svg) |
