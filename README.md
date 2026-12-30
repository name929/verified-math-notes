# 数学与棋盘问题题解 · Verified math notes

这里收录 29 组公开问题的解答、构造与精确计算。各篇列明题源、证明和复核方式。

## 本次新增的九篇题解

**共圆圆盘的奇数覆盖面积。** 在平面上放奇数个单位圆盘，只把被覆盖奇数次的地方涂色。如果所有圆心在同一个圆上，涂色面积总不小于一个圆盘的面积。成对去掉重合圆盘后，恰剩一个圆盘时取等号。[完整证明与两套整数核验程序](odd-circle/README.md)处理了 [Carmel 与 Pinchasi 论文末页](https://ajc.maths.uq.edu.au/pdf/87/ajc_v87_p148.pdf)留下的半径大于 1 的情形。去掉共圆条件后[已有反例](https://arxiv.org/abs/2606.08337)。

[English proof of the odd area bound for disks with concyclic centers](odd-circle/Proof.md)

| 题源 | 题解 | 结果与复核 |
|---|---|---|
| 2023 | [奇数个圆心共圆的单位圆盘](odd-circle/README.md) | 证明所有半径下的面积下界与等号条件。两套独立程序分别覆盖 321 和 45,076 个闭区间。另有高维球的推论。 |
| 2000 | [任意进制、任意窗口的连续数字求和](window-sums/README.md) | 判定值域、归零、普通循环与发散，证明发散时位数至少按指数增长。正反两种分词算法复算 25 组记录，修正一张旧表中的 6 个数。 |
| 2000 | [所有进制中的二周期和三周期](short-cycles/README.md) | 证明原页的二周期猜想，列出全部三周期及五进制的例外。另核对 2 至 12 进制的所有长度。 |
| 2011、2015 | [相邻数字乘积迭代](pair-products/README.md) | 每个初值最终归零或出现连续三个 8 并发散。证明不存在非零循环，给出最优步数界和极小发散片段的分类。 |
| 2013 | [星凸多格形的唯一骨牌铺法](star-dominoes/README.md) | 对全部规模给出无重复枚举与数量级证明。用 12 块骨牌，按平移等同计有 520,836 种图形。 |
| 2015 | [圆形台球桌的回归轨道](billiard-returns/README.md) | 任意起始半径下分别数全部回归与首次回归方向，处理相切与重复，另用两套实根计数比对 132 组参数。 |
| 2015 | [奇数颗弹珠的嵌套袋子](odd-bags/README.md) | 整数递推及两个方向的拟多项式和首项。九颗弹珠装入四个袋子共 88 种，另用原始归属关系验证。 |
| MathPages | [用平均距离反复造三角形](triangle-mean/README.md) | 证明每两步的相对极差至少缩小一成，三边收敛到同一正数。给出渐近速率和 3、4、5 例子的严格误差界。 |
| 2014 | [三个平移凸体的单重、双重覆盖](three-disks/README.md) | 从三个圆盘推广到任意维的中心对称凸体，构造分片反射，刻画所有等号情形。 |

两篇 2000 年的题解研究同一组问题。第一篇给出所有周期的有限判定方法，第二篇给出短周期的显式公式。相邻数字乘积是另一个运算。两篇覆盖问题也有不同的假设，一篇允许任意奇数个共圆圆心，另一篇允许任意形状的中心对称凸体但只取三个平移。

这里把原帖、已有方法与本文推导分开说明。各篇的年份指所引问题或文献的年份。MathPages 那篇未核实最早发表日期。公开检索可能遗漏材料，文稿尚未经过同行评议，不作首证声明。有限计算用于证明的地方说明了覆盖范围和误差控制，样例测试不代替一般证明。

## 数字迭代、极值排列与披萨定理

| 原题 | 解答 | 怎么复核 |
|---|---|---|
| [2000 年提出、2011 年修订的数字迭代问题](expanding-loops/README.md) | 前人列出的 24 个扩张循环确实齐全。7 位足以区分 160 个相位。原帖中关于整项重复出现的说法有反例。 | 三套程序，其中一套不依赖候选表，自行推导全部循环 |
| [2012 年的极值排列计数](extremal-positions/README.md) | 判定唯一长单调子列的位置能否实现，构造对应排列，再对任意规模精确计数。可行比例趋向一半。 | 小规模穷举、逐个核查构造和精确分数误差界 |
| [2015 年的原始数猜想](primitive-prefixes/README.md) | 16161、1616161 等无穷多个数在第九步延长自己，且没有前驱，推翻了有限性猜想。 | 九步手算证明和独立的前驱检查程序 |
| [2015 年的披萨定理逆问题](reverse-pizza/README.md) | 对面积有限且为正的闭凸形状，任意交点与方向都能公平分配，当且仅当形状是圆盘且刀数为至少 4 的偶数。 | 完整解析证明，另用椭圆精确恒等式和角度积分检查 |

两篇数字迭代笔记解答不同问题。第一篇证明已知名单的完备性，第三篇给出独立的无限反例族。极值排列一题与下一组中的下标计数来自同一位提问者，两题的边界条件和答案不同。

截至 2026 年 12 月 30 日，按原题、等价表述、相关论文和具体结果检索，未找到以上四个问题更早的公开完整解答。各篇区分已有成果和本次推导。公开检索可能遗漏资料，本站不主张全球首证，题解尚未经过同行评议。

## 置换、下标集合、消除游戏与三角形切割

| 提出年份 | 原题与题解 | 结果 | 复核方式 |
|---|---|---|---|
| 1995 | [置换循环最终都会变成恒等置换吗？](loops/README.md) | 不会。把五个符号的 120 种排列各用一次排成一圈，第 16 轮与第 4 轮逐项相同，之后永远循环。 | 两种算法逐项验证。另给出两个 60 元素的反例，分别覆盖两种起点顺序。 |
| 2012 | [有多少个下标集合满足全部限制？](index-sets/README.md) | 给出任意正整数 $n$ 的精确计数方法，并证明合格比例趋向 $1/2$。 | 解析证明与小规模独立穷举 |
| 2013 | [消除游戏开局就无解的概率有多大？](matchless/README.md) | 四色 6×6 棋盘约每 604 万局出现一次。8×8 棋盘要把概率压到十亿分之一以下，最多用 4 种颜色。 | 精确计数，用整数不等式排除所有更大的颜色数 |
| 2016 | [一刀切开正三角形，不能翻面时能否用一块盖住另一块？](triangle-cut/README.md) | 给出判定条件和精确概率，约为 72.0578%。 | 逐角度证明与有理数误差界，核实小数点后 30 位 |

下方两批早期笔记还包括已知结果的独立推导和限定范围的计算，各篇分别说明了范围与出处。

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

To reproduce the nine studies listed first, run `python3 verify.py --further`. This uses only the Python 3.10+ standard library. Keep assertions enabled. The full run includes the 12-domino enumeration, both searches for terminating words, and both interval certificates for the odd area problem. It can take several minutes. For a faster check of one study, use the commands in its own directory.

Use `python3 verify.py --new` for the four studies on expanding loops, extremal positions, primitive prefixes and the converse pizza theorem. These also need only Python 3.10+ with assertions enabled.

For the four studies (permutation loops, index sets, matchless boards and triangle cutting), use `python3 verify.py --studies`. This command needs Python 3.10 or newer and a C++17 compiler named `g++`. It compiles the board counter in a temporary directory.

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
