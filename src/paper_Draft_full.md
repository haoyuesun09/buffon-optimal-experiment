# 布丰投针的最优实验设计：期望线性性、支配定理与立体学应用

## 摘要

布丰投针（1777）是几何概率与蒙特卡洛方法的共同起点。这项研究的起点却是一张餐桌上的披萨：沿圆心切开得到一束过心直径，让人想起古人用内接多边形逼近圆周率的"割圆术"，于是冒出一个朴素猜想——如果把这束直径看作布丰投针，不是随机投，而是按规律分布的角度投，会不会冒出新的特殊常数？这个来自生活的观察最终长成了一项系统的实验设计研究。本文首先用期望的线性性给出 Buffon 交点公式与 Barbier"面条定理"的一个统一而简短的证明；随后把投针实验重新定位为一个**可优化的统计实验**：对"经典压线计数"与"角度平均"两类 $\pi$ 估计量，我们推导了二者对任意针长比 $r=L/d$ 成立（包括 $L>d$ 的多交点情形）的精确方差公式，证明了一个支配定理——**角度平均估计量的方差恒不大于任何压线计数估计量，长针只能渐近逼近而不能反超**——并给出控制变量法在该模型中"oracle 有增益、pilot 必亏损"的循环性刻画；同时证明对偶采样对角度平均严格无效。我们还给出交点数的**完整分布**，证明其方差与均值之比在唯一临界针长比 $r_*\approx 6.44$ 处发生"欠分散→过分散"相变（Poisson 近似仅在一点成立），并证明角度平均估计量恰好达到 Cramér–Rao 下界，从而在"用角度估 $\pi$"一类方法中**绝对最优**。当角度可主动设计时，分层等分网格把问题从蒙特卡洛转化为数值积分，我们给出闭式解 $\hat\pi_{\text{strat}}=N\sin(\pi/N)$，其误差为 $-\pi^3/(6N^2)+O(N^{-4})$，并指出这一"最优布丰实验"在极限下恰好重现阿基米德割圆术。最后，我们将交点计数思想迁移到立体学，给出现实中测量曲线总长度的公式 $L=\frac{\pi}{2}dI$，以五个已知真长的数字标本（圆、正弦波、随机曲线、Koch 分形曲线、叶脉网络）系统验证该公式的无偏性、各向同性条件与误差标度，并给出三个居家可执行的验证实验。第 3.8 节将全部分析推广到正交网格（Buffon–Laplace）：计数估计的方差地板由 $2.3065/N$ 降至 $0.0943/N$（24.5 倍），且我们证明可设计角度族 $\hat\pi(\delta)=N\sin(\pi/N)/\cos(\pi(2\delta-1)/N)$ 具有闭式——阿基米德中点网格**并非最优**，存在使 $N^{-2}$ 首项精确对消的高斯偏移 $\delta_\pm=(1\pm1/\sqrt3)/2$，误差达 $O(N^{-4})$。第 3.9 节处理全篇隐含的均匀投放假设：方向偏倚使两类估计量**同时**产生相同系统偏差 $2/\mu_f$；偏差只由投放密度的偶次余弦谐波驱动（奇次谐波与正弦项不可辨识），基于角度样本矩的修正估计量将偏差压低 2–3 个数量级，且正交网格对一阶各向异性精确免疫；针锁定在固定角时 $\hat\pi\to2/|\sin\alpha|$，存在唯一无偏角 $\alpha^*=\arcsin(2/\pi)\approx39.54^\circ$（命题 3.22），正是固定方向立体学切片的对偶。第 4.5 节把长度公式升到三维：线段与平行平面族的期望交点数恰为 $L/(2d)$——π 在此消失，且 $c_n=\Gamma(n/2)/(\sqrt\pi\Gamma((n+1)/2))$ 说明 π 只是二维探针几何的痕迹（奇数维为有理数）；三维各向异性仅经偶次 Legendre 矩致偏，可用切向量样本矩修正（定理 4.6、表 4.4）。这些结果面向所有"靠计数测长度"的人：处理切片的立体学工作者与病理医生、测量孔隙率的材料研究者，以及想把投针实验从"重复"变成"优化"的教师。

**关键词**：布丰投针；几何概率；蒙特卡洛；方差分析；支配定理；阿基米德割圆术；立体学

## Abstract

Buffon's needle (1777) is the common ancestor of geometric probability and the Monte Carlo method. The question behind this paper began with a pizza: slicing one through its center gives a fan of diameters, which called to mind the ancient "circle-cutting" idea of approximating $\pi$ by inscribed polygons and prompted a simple guess, what if those diameters were treated as Buffon needles thrown at regularly spaced angles rather than at random? That observation at a dinner table grows into a systematic study of experimental design. We first give a unified short proof of the Buffon crossing formula and Barbier's noodle theorem via linearity of expectation. We then recast the needle-throwing experiment as an *optimizable statistical experiment*: for the two natural estimators of $\pi$ — classic crossing counting and angle averaging — we derive exact variance formulas valid for every needle ratio $r=L/d$, including the multi-crossing regime $L>d$. A domination theorem is proved: **the angle-average estimator is never worse in variance than any crossing-counting estimator; long needles only approach, and never beat, it asymptotically.** We further show that antithetic sampling is strictly useless for the angle-averaged estimator, and that control variates are circular in this model (an oracle mean yields variance reduction, while any data-driven pilot is provably worse than plain counting). We also characterize the **full distribution** of the crossing count: its variance-to-mean ratio undergoes an "under-dispersion → over-dispersion" phase transition at the unique threshold $r_*\approx 6.44$ (so the Poisson approximation is valid at a single point only), and the angle-averaging estimator is shown to attain the Cramér–Rao lower bound — it is **absolutely optimal** among all methods that estimate $\pi$ from angles. When angles can be designed, stratification turns the problem into numerical integration; the closed form $\hat\pi_{\text{strat}} = N\sin(\pi/N)$ with error $-\pi^3/(6N^2)$ shows that the optimal Buffon experiment rediscovers Archimedes' polygonal approximation of $\pi$. Finally, we transfer the crossing-counting idea to stereology, presenting the length-estimation formula $L = (\pi/2)\,d\,I$; the formula is validated on five digital specimens of known true length (circle, sinusoid, random curve, Koch fractal, leaf-vein network) for unbiasedness, isotropy requirements and error scaling, and three home-lab verification experiments are designed. Section 3.8 extends the whole analysis to the orthogonal grid (Buffon–Laplace): the counting estimator's variance floor drops from $2.3065/N$ to $0.0943/N$ (a factor 24.5), and the offset-grid family $\hat\pi(\delta)=N\sin(\pi/N)/\cos(\pi(2\delta-1)/N)$ is shown to have a closed form — the Archimedean midpoint grid is **not** design-optimal: Gauss-type offsets $\delta_\pm=(1\pm1/\sqrt3)/2$ annihilate the $N^{-2}$ leading error, reaching $O(N^{-4})$.

**Keywords**: Buffon's needle; geometric probability; Monte Carlo; variance analysis; domination theorem; Archimedes' method; stereology

---

# 第 1 章  引言与研究背景

## 1.1 研究动机

一位病理医生手里有一张染色的肌肉切片，她要回答一个听上去很简单的问题：这里面所有毛细血管加起来有多长？没有人能把毛细血管网络一根根解开，于是她换了个办法——在切片上铺一张网格，数血管穿过网格线的交点，再乘一个常数。算术只要几秒钟；算术背后的那个问题却不是：**这个数有多准？什么样的实验能让它尽可能准？**

本文回答的就是这个问题——只不过它从这门学科最古老的实验讲起。而通往这个问题的路，并非始于文献，而是始于餐桌上的一张披萨，和一段短视频。把披萨沿圆心切开，得到的是一束交于同一点的直径；那段视频里有人用内接三角形、内接多边形配合三角函数去逼近 $\pi$，正是古人"割圆术"的思路（阿基米德的多边形法，在中国由祖冲之推向极高精度的割圆术）。两个画面撞在一起的瞬间，我冒出一个很朴素的念头：如果把这些**披萨的过心直径看成布丰投针**，针不是随机投，而是按**规律分布的角度**投，会不会出现某个新的特殊值，或者藏在角度里的巧合？

这个几乎谈不上"研究"的念头，恰好包含了整篇论文。规律角度正是 3.4.2 节的分层设计，其闭式 $N\sin(\pi/N)$ *就是*阿基米德割圆术：餐桌上的披萨与古人的割圆术，原来是同一个实验被看了两遍。把问题再往前推一步（3.8 节）会发现，显而易见的等分网格并非最优，真正最优的是高斯偏移 $\delta_\pm=(1\pm1/\sqrt3)/2$，它使 $N^{-2}$ 首项精确对消，误差达 $O(N^{-4})$。特殊值确实存在——只是不是当初预期的那个。而继续追问"为什么概率公式里会出现 $\pi$"，又带来了本文更深的一次转向：问题的核心并非"估 $\pi$"，而是"用交点计数量曲线长度"（第 4 章）。

*作者注：关于问题的缘起。* 我把这一串日常观察——沿圆心切开的披萨、讲割圆术的短视频，以及"规律角度也许会给出特殊常数"的猜测——记在这里，是作为研究思路的来路，而非文献引用。正式的数学文献来源见 1.2 节与参考文献；这个观察本身属于作者。

布丰投针问题（Buffon's needle problem）是 1777 年法国自然学家乔治-路易·勒克莱尔（Georges-Louis Leclerc, comte de Buffon）在其著作《道德算术随笔》（*Essai d'arithmétique morale*）中提出的一个经典问题：在平面上画出等间距 $d$ 的平行线，随机抛下一根长度为 $L$（设 $L\le d$）的针，求针与某条线相交的概率。Buffon 给出的答案是

$$P = \frac{2L}{\pi d}.$$

由此可反解出 $\pi$ 的估计值——只要做足够多次实验，统计针压线的频率，就可以用实验数据逼近圆周率。这个结果被公认为是**蒙特卡洛（Monte Carlo）方法思想的鼻祖**：比该名称在 20 世纪 40 年代中后期由 Ulam、von Neumann 与 Metropolis 等人正式确立（方法论文献见 Metropolis & Ulam, 1949）早了近两个世纪。

本研究起源于高中数学课堂上对该问题的直觉追问："为什么概率公式里会出现 $\pi$？"这个追问引导我深入分析该问题的几何结构与概率本质，最终发现：**这个问题的核心并不是"如何估 $\pi$"，而是"如何用交点计数来度量曲线长度"。**

基于这个认识，本文围绕布丰投针问题展开四项工作：

1. 用**期望的线性性**重新推导布丰交点公式，明确其与 Barbier（1860）Buffon's noodle 定理的关系；
2. 对两类蒙特卡洛估计量进行系统的**方差比较与实验设计研究**，给出最优实验配置建议；
3. 在分布层面刻画交点数：证明**过分散相变**（临界针长比 $r_*\approx 6.44$）与角度平均估计量的 **Cramér–Rao 最优性**；
4. 将上述思想迁移到**立体学**（stereology）的现实应用中，以数字化实验验证交点计数估计长度的公式，并给出居家可执行的验证方案。

---

## 1.2 历史脉络与文献

布丰于 1777 年在 *Essai d'arithmétique morale* 中首次提出投针问题并给出解法。Laplace（1812）给出了更严格的推导，并推广到正交网格的情形（Buffon–Laplace 问题）。Barbier（1860）不依赖积分，用纯几何方法证明了"任意形状曲线期望交叉数只与长度有关"——即 Buffon's noodle 定理，并由此导出定宽曲线周长公式（Barbier 定理）。

19 世纪至 20 世纪初，Wolf（1850）、Smith（1855）、Fox（1884）、Lazzarini（1901）等人报告了投针估 $\pi$ 的实验（历史数据汇总见 Gridgeman，1960）。Lazzarini 报告投掷 3408 次得到 3.1415929——恰好是有理数 $355/113$。Gridgeman（1960）指出其中的人为痕迹：$3408=213\times16$，只要在交点数恰好凑成 $1808=16\times113$ 的时刻停止实验，就能"命中" $355/113$，而诚实实验做到这一点的概率微乎其微；Badger（1994）对这一"幸运近似"做了定量分析。该争议如今成为科学方法论中"可选停止偏差"的经典案例，也提示我们：布丰实验的统计性质本身值得严格分析。

立体学的思想源头是 19 世纪地质学中的体视学计量（Delesse，1848），Smith 与 Guttman（1953）将布丰式的随机线探针思想直接引入三维结构的截面分析，建立公式

$$B_A = \frac{\pi}{2}\, I_L,$$

其中 $B_A$ 为单位面积的边界长度，$I_L$ 为单位长度探测线与边界的交点数。Cruz-Orive（1997）则对"单个对象"的总长度、总面积估计做了系统处理。

此后这门技术在定量病理与神经科学中变成了常规手段：设计型立体学有了标准教科书（Baddeley 与 Vedel Jensen, 2005; Mouton, 2011; West, 2012），面向病理医生的操作指南（Schmitz 与 Hof, 2005; Brown, 2017），以及把探针视为点过程的空间统计学表述（Baddeley, Rubak 与 Turner, 2015）。但这一脉文献有一个默认前提：探针必须**随机且各向同性**；至于由此得到的估计有多准、什么设计能让它最准，通常交给经验法则。与此同时，仿真的统计学另有成熟理论——最优实验设计（Kiefer, 1959; Pukelsheim, 2006）、拟蒙特卡洛（Niederreiter, 1992; Dick, Kuo 与 Sloan, 2013; Giles, 2015）以及通用的蒙特卡洛方法（Kroese, Taimre 与 Botev, 2011; Owen, 2013）——但这些工具很少被用来打磨那些最经典的几何概率估计量。本文正落在这一空隙里。

---

## 1.3 本文结构

- 第 2 章：用期望线性性重新推导布丰交点公式，并说明 Barbier 的推广；
- 第 3 章：引入蒙特卡洛两种估计量，做系统的方差比较与实验设计研究；
- 第 4 章：展示立体学应用与现实验证方法；
- 第 5 章：结论与展望。

如果把它读成一串问题而不是章节，本文只问三件事：
1. **哪种估计量更好，好多少？**（3.2–3.3 节与定理 3.3：角度平均支配一切计数法，且差距永不闭合；定理 3.11 进一步说明它达到 Cramér–Rao 下界。）
2. **误差到底长什么样？**（3.7 节给出交点数的精确分布，并定位唯一临界点 $r_*\approx6.44$——Poisson 近似只在此处成立。）
3. **什么设计让误差最小？**（3.8 节：加一族正交线使方差地板降 24.5 倍，双参数偏移族可达 $O(N^{-4})$；3.9 节：投放本身不均匀时会发生什么、如何修正。）

![图 1.1 全文架构](plot_framework_cn.png)

图 1.1：论证的八个环节及其连接——蓝色为理论与最优性，紫色为分布层面，绿色为设计与稳健性，橙色为应用。第 4 章把这套工具带回测量，包括 4.5 节的三维平面探针版本。

---

## 1.4 本文的贡献与创新点

本文不追求"关于 $\pi$ 的新定理"，而是在布丰框架内做出可核查的增量。下表逐项对照"文献现状—本文增量"，把创新边界摆到明处：

| # | 主题 | 文献现状 | 本文增量 |
|---|---|---|---|
| 1 | 期望线性性证明（第 2 章） | Buffon (1777)、Barbier (1860) 经典结果 | 教学式重证，作为全文唯一工具引入，不作为创新点 |
| 2 | 长针（$L>d$）的精确方差与支配定理 3.3 | 教材与科普普遍止于 $L\le d$；对 $L>d$ 多以 Poisson 近似带过 | 对一切 $r$ 成立的精确恒等式 $N\mathrm{Var}_{\text{classic}} = N\mathrm{Var}_{\text{clean}} + (\pi^2/2r)^2 R(r)$；证明角度平均法一致占优、长针只能逼近不可反超——纠正"针越长越准"的普遍直觉 |
| 3 | 交点数的完整分布与过分散相变（引理 3.7、定理 3.9） | 交点数在周期线格上的分布与分散性，据我们所知未被完整给出 | 条件两点分布 + 闭式 PMF；分散度在唯一临界值 $r_*\approx6.4403$ 处穿越 1 的"欠分散→过分散"相变；Poisson 近似仅在一点成立 |
| 4 | 角度平均估计量的最优性（定理 3.11） | "角度平均比较好"停留在直觉层面 | 证明其为稳健无偏类中唯一的 UMVU，恰好达到 Cramér–Rao 下界——"绝对最优" |
| 5 | 方差缩减的负面定理（引理 3.4、定理 3.6） | 文献多以"有效"案例呈现方差缩减技术 | 证明对偶采样严格有害、控制变量"oracle 循环 / pilot 定亏 $\sqrt2$"——把可行设计收敛到唯一路径 |
| 6 | 立体学连接（4.1、4.3 节） | $L=\tfrac\pi2 dI$ 为标准公式 | 固定方向偏差的精确理论 $(\pi/2)\,\mathrm{TV}_y/L-1$ 及其数字实验验证；误差 $\mathrm{sd}\propto1/\sqrt J$ 标度；从理论上解释立体学"多方向切片"的实践 |
| 7 | 正交网格完整解与设计原理（3.8 节） | Buffon–Laplace 概率为经典；其**估计量方差地板**与**可设计网格的最优偏移**未见系统处理 | 网格恒等式与双重支配（定理 3.13）：地板 $2.3065/N\to0.0943/N$（24.5 倍）且与 3.11 相容；偏移族闭式 $\hat\pi(\delta)=N\sin(\pi/N)/\cos(\pi(2\delta-1)/N)$：中点（阿基米德）**非最优**，$\delta_\pm$ 为类内唯一 $O(N^{-4})$ 设计（命题 3.15–3.16，图 3.3） |
| 8 | 非均匀（各向异性）投放（3.9 节） | 几乎所有处理都默认投放角均匀，未检验该假设的代价 | 两类估计量同受同一偏差因子 $2/\mu_f$（定理 3.17）；偏差仅由偶次余弦谐波驱动、奇次与正弦项不可辨识（引理 3.18、定理 3.19）；角度样本矩修正将偏差压低 2–3 个数量级（定理 3.20），且正交网格对一阶各向异性精确免疫（命题 3.21） |
| 9 | 锁死朝向与唯一无偏角（3.9.1 节） | 小扰动式的各向异性分析未覆盖"完全定向"这一极端 | 对一切 $r$ 有 $\hat\pi\to2/|\sin\alpha|$，唯一无偏角 $\alpha^*=\arcsin(2/\pi)\approx39.5402^\circ$（命题 3.22、表 3.10、图 3.7）；随机化瞄准或自转恢复无偏；倒数偏差比表明固定方向立体学切片是其对偶问题 |
| 10 | 三维探针与 $\pi$ 的消失（4.5 节） | 经典三维布丰问题给出平均交点数；$\pi$ 在维数阶梯中的角色与各向异性修正较少展开 | 平行平面探针的期望交点数精确为 $L/(2d)$，维数阶梯 $c_n=\Gamma(n/2)/(\sqrt\pi\,\Gamma((n+1)/2))$ 显示 $\pi$ 只是平面探针几何的痕迹（奇数维为有理数）；三维各向异性仅通过偶次 Legendre 矩进入，可由切向量样本矩修正（定理 4.6、表 4.4） |

概括为一句话：本文把布丰投针从"估计 $\pi$ 的古董游戏"重建为**可严格优化的统计实验**，并给出三层递进的刻画——相对最优（支配定理 3.3）、分布层面（过分散相变定理 3.9）、绝对最优（有效估计定理 3.11）；再用两个负面定理封死其余路径，把分析扩展到非均匀与锁死朝向投放以及三维情形，最后把同一工具接到现实测量（立体学）并定量验证。全部断言都有固定种子、可一键复现的脚本支撑（附录 A）。

---

# 第 2 章  布丰投针与 Barbier 定理的期望推导

## 2.1 问题设定

在平面上画出间距为 $d$ 的无穷多条平行直线。取一根长度为 $L$ 的针，且设 $L\le d$。针的位置完全由以下两个随机变量描述：

- $y$：针的**中心**到它最近那条线的**垂直距离**，取值范围 $[0,\,d/2]$；
- $\theta$：针与平行线方向的**夹角**，取值范围 $[0,\,\pi/2]$（由对称性，只需考虑此区间）。

假设投掷是**均匀随机**的，即 $y$ 在 $[0,d/2]$ 上均匀分布，$\theta$ 在 $[0,\pi/2]$ 上均匀分布，且两者独立。

## 2.2 相交的几何判据

针压线的充要条件是：中心到最近线的距离不超过针的"半竖直投影"

$$y \le \frac{L}{2}\sin\theta.$$

固定 $\theta$ 时，中心 $y$ 落在长度为 $\frac{L}{2}\sin\theta$ 的危险区间内时针会压线。由于 $y$ 在 $[0,d/2]$ 上均匀分布，固定 $\theta$ 时的压线概率为

$$P_\theta=\frac{L\sin\theta}{d},$$

其中 $P_\theta$ 表示给定针角 $\theta$ 时单针压线的条件概率。

## 2.3 期望推导（核心）

对 $\theta$ 取平均（即求数学期望），得到总压线概率：

$$P = \frac{1}{\pi/2}\int_{0}^{\pi/2} \frac{L\sin\theta}{d}\,d\theta
= \frac{2L}{\pi d}\cdot\Big[-\cos\theta\Big]_{0}^{\pi/2}
= \frac{2L}{\pi d}.$$

另一种等价的表述是利用**期望的线性性**：对每根针 $i$，记其"压线指示"为 $I_i\in\{0,1\}$，则

$$\mathbb{E}[I_i] = \frac{1}{\pi/2}\int_0^{\pi/2} \frac{L\sin\theta}{d}\,d\theta = \frac{2L}{\pi d}.$$

对于 $N$ 根针的总交点数 $C=\sum I_i$，由期望的线性性

$$\mathbb{E}[C] = N\cdot\frac{2L}{\pi d}.$$

这是本研究的**基本公式**，后续所有分析都建立在此之上。

**注（LOTUS：无意识统计学家定律）.** 上面能直接对 $\theta$ 积分、而不去求"压线指示量"的分布，依据正是**无意识统计学家定律**（Law of the Unconscious Statistician）：
$$\mathbb E[g(\Theta)]=\int g(\theta)\,f_\Theta(\theta)\,\mathrm d\theta,$$
它允许我们在**原随机变量的分布**上加权，而不必先导出 $g(\Theta)$ 的分布。全文只用这一条：本章的压线指示 $g(\theta)=\mathbf 1\{Y\le\frac{L}{2}|\sin\theta|\}$、3.9 节的各向异性泛函 $\mu_f=\mathbb E_f|\sin\theta|$、4.5 节的球面平均 $\mathbb E_{S^2}|\cos\theta|$，都是它的直接应用。作为对照：若真去求 $|\sin\Theta|$ 的分布，会得到反正弦密度 $\frac{2}{\pi\sqrt{1-y^{2}}}$（在 $0,1$ 两端发散）——本文从未需要它；三维情形下 $|\cos\Theta|$ 恰好在 $[0,1]$ 上均匀，同样是一句 LOTUS 就能看出的事。

## 2.4 Barbier 推广：Buffon's Noodle

Barbier（1860）证明：将任意形状的曲线（不限于直针）弯成任意曲线，只要总长度是 $L$，它随机抛在间距 $d$ 的平行线上，期望交点数仍然是

$$\mathbb{E}[N] = \frac{2L}{\pi d}.$$

证明的关键是**期望的线性性**：将曲线切成无数微元 $ds$，每个微元贡献的期望交点为 $\frac{2\,ds}{\pi d}$，对所有微元求和即得总期望 $= \frac{2L}{\pi d}$，与形状无关。

**推论（Barbier 定理）**：任意定宽曲线（在任何方向上宽度都相同的凸曲线）的周长等于 $\pi$ 乘以其宽度。证明思路：对固定方向的线族，凸闭曲线的每条穿过的直线恰贡献 $2$ 个交点，而穿过的直线条数对随机平移取平均恰为"竖直宽度$/d$"，故期望交点数为 $2w/d$（$w$ 为该方向的宽度）。定宽曲线在**一切**方向宽度相同，故其期望交点数与直径为 $w$ 的圆完全相同；再由面条定理 $\mathbb{E}[N]=2L/(\pi d)$ 反解即得 $L=\pi w$。

---

# 第 3 章  蒙特卡洛估计量的方差比较与最优实验设计

> 配套脚本：`buffon_optimal_experiment.py`（模拟与图 3.1/3.2）、`verify_final.py`（理论断言审计）；输出图：`plot_convergence.png`、`plot_variance.png`。

## 3.1  研究动机

前文中我们用**期望的线性性**证明了：对任意长度为 $L$ 的平面曲线（直针、折针、任意曲线），落在间距为 $d$ 的平行线上时，期望交点数满足

$$\mathbb{E}[N]=\frac{2L}{\pi d},$$

且与形状无关（Buffon 1777；Laplace 1812；Barbier 1860）。由此可导出两类估计 $\pi$ 的蒙特卡洛方法。本章的问题是：**如果目标是"用布丰实验最省成本地估计 $\pi$"，哪一种方法最好？线长、线间距、采样方式又该如何选择？**

这是一个**实验设计**（experimental design）问题。我们的贡献不是提出新定理，而是对同一几何框架下的几种估计量做系统的方差比较，并给出**可操作的"最优实验配置"建议**；本章与第二章的"期望线性性理论推导"、第四章的"立体学应用"构成"理论—优化—应用"的完整闭环。

---

## 3.2  两种源自布丰框架的估计量

设 $r=L/d$ 为针长与线间距之比。

### 估计量 I：经典压线计数

投掷 $N$ 根针，统计总压线次数 $C$，取 $\hat p=C/N$ 估计单针压线概率 $p=2r/\pi$。反解得

$$\hat\pi_{\text{classic}}=\frac{2L\,N}{d\,C}=\frac{2r}{\hat p}.$$

当 $L\le d$（$r\le 1$）时，单针最多压一条线，$C\sim\mathrm{Bin}(N,p)$，$p=2r/\pi$。当 $L>d$ 时，单针可压多条线，$C$ 是总交点数，仍有 $p:=\mathbb{E}[C/N]=2r/\pi$，但 $C$ 不再是二项分布。

### 估计量 II：角度平均（干净式）

第二章我们用固定 $\theta$ 后中心危险区间长度的积分，得到

$$\mathbb{E}[N_i\mid\theta_i]=\frac{L|\sin\theta_i|}{d}=r|\sin\theta_i|,$$

取平均后正是 $p=2r/\pi$。若直接利用

$$\pi=\frac{2}{\mathbb{E}[|\sin\theta|]},$$

可得**仅依赖角度**的估计量

$$\hat\pi_{\text{clean}}=\frac{2N}{\sum_{i=1}^{N}|\sin\theta_i|}=\frac{2}{\frac{1}{N}\sum_{i=1}^{N}|\sin\theta_i|}.$$

注意 $d$ 与 $L$ 在式中完全消去；它本质上是积分

$$\mathbb{E}[|\sin\theta|]=\frac{1}{2\pi}\int_0^{2\pi}|\sin\theta|\,d\theta=\frac{2}{\pi}$$

的蒙特卡洛估计。

---

## 3.3  方差推导：delta 方法

**引理 3.1.** 设 $\theta\sim\mathrm{U}(0,2\pi)$，则
$$\mu:=\mathbb{E}|\sin\theta|=\frac{2}{\pi},\qquad \sigma^2:=\mathrm{Var}(|\sin\theta|)=\frac12-\frac{4}{\pi^2}\approx0.094715.$$

*证明.* 直接积分即可，$|\sin\theta|$ 在四个象限对称。$\square$

### 3.3.1  干净估计量的方差

写 $\hat\pi_{\text{clean}}=2/\bar S$，其中 $\bar S=\frac1N\sum|\sin\theta_i|$，$\bar S\to\mu$。由 delta 方法，

$$\mathrm{Var}\!\left(\frac{2}{\bar S}\right)\approx\left(\frac{2}{\mu^2}\right)^2\!\cdot\frac{\sigma^2}{N}=\frac{\pi^4}{4}\cdot\frac{\sigma^2}{N}.$$

代入 $\sigma^2$ 得

$$\boxed{\mathrm{Var}(\hat\pi_{\text{clean}})\approx\frac{2.3065}{N}},\qquad \boxed{\mathrm{RMSE}(\hat\pi_{\text{clean}})\approx\frac{1.5187}{\sqrt N}}.$$

这是一个**与几何参数 $d,L,r$ 完全无关**的结果：只要你能均匀随机地取得角度，方差只由 $N$ 决定。

### 3.3.2  经典估计量（$r\le 1$）的方差

此时 $C\sim\mathrm{Bin}(N,p)$，$p=2r/\pi$，$\hat p=C/N$，$\hat\pi=2r/\hat p$。把 $\hat p$ 看作随机变量，delta 方法给出

$$\mathrm{Var}(\hat\pi)\approx\left(\frac{2r}{p^2}\right)^2\!\cdot\frac{p(1-p)}{N}=\frac{4r^2(1-p)}{p^3N}.$$

代入 $p=2r/\pi$ 化简：

$$\boxed{\mathrm{Var}(\hat\pi_{\text{classic}})\approx\frac{\pi^3/(2r)-\pi^2}{N}},\qquad\boxed{\mathrm{RMSE}(\hat\pi_{\text{classic}})\approx\frac{\sqrt{\pi^3/(2r)-\pi^2}}{\sqrt N}}.$$

几个典型值：

| $r=L/d$ | $\mathrm{RMSE}\times\sqrt N$ |
|---|---|
| $0.2$ | $8.22$ |
| $0.5$ | $4.60$ |
| $1.0$ | $2.37$ |

$r$ 越小（针很短），方差越大；$r=1$（针长等于线间距）是单交点 regime 中的最优选择。

### 3.3.3  长针多交点 regime（$r>1$）的精确方差

当 $L>d$ 时，单针可跨多条线，交点数 $X$ 不再服从二项分布。设 $d=1$，记针中心的**绝对**垂直坐标 $y\sim U[0,1)$（平移周期性允许只取一个完整格子；该约定的严格表述与证明见引理 3.7），给定 $\theta$ 记
$$u=r\sin\theta=n+\alpha,\qquad n=\lfloor u\rfloor,\ \alpha=\{u\}\in[0,1),$$
即针的竖直半跨 $h=\tfrac12 r\sin\theta$ 使其覆盖 $n$ 或 $n+1$ 条线（各以概率 $1-\alpha,\alpha$）。于是
$$\mathbb{E}[X\mid\theta]=r\sin\theta,\qquad \mathrm{Var}(X\mid\theta)=\alpha(1-\alpha).$$

**引理 3.2（全方差分解）.** 记 $\alpha(\theta)=\{r\sin\theta\}$，则单针交点数的精确方差为
$$\mathrm{Var}(X)=\underbrace{\mathbb{E}[\alpha(1-\alpha)]}_{=:R(r)}+r^2\,\mathrm{Var}(\sin\theta),\qquad \mathrm{Var}(\sin\theta)=\tfrac12-\tfrac{4}{\pi^2}.$$
*证明.* 由全方差公式 $\mathrm{Var}(X)=\mathbb{E}[\mathrm{Var}(X\mid\theta)]+\mathrm{Var}(\mathbb{E}[X\mid\theta])$，其中第一项 $=\mathbb{E}[\alpha(1-\alpha)]=R(r)$，第二项 $=\mathrm{Var}(r\sin\theta)=r^2\mathrm{Var}(\sin\theta)$。$\square$

当 $r\le1$ 时 $\alpha=r\sin\theta$ 无整数跨越，可闭式算出 $R(r)=\frac{2r}{\pi}-\frac{r^2}{2}$，代回即得 $\mathrm{Var}(X)=p(1-p)$（$p=2r/\pi$），与 3.3.2 节一致——这验证了引理在短针情形的正确性。$r>1$ 时 $R(r)$ 无初等闭式，但可用高精度数值积分计算；其值**渐近**趋于 $\frac16$（因为 $\{r\sin\theta\}$ 渐近均匀分布于 $[0,1)$，而 $\mathbb{E}[U(1-U)]=\frac16$），但并非单调：在 $r\in(1,3)$ 内有明显振荡（如 $R(1.5)=0.1826$ 反而大于 $R(2)=0.1452$），$r\gtrsim 5$ 后才整体平稳地趋近 $\frac16$。

将引理代入 delta 方法 $\mathrm{Var}(\hat\pi_{\text{classic}})\approx\big(\frac{\pi^2}{2r}\big)^2\frac{\mathrm{Var}(X)}{N}$，得
$$\boxed{\;\mathrm{Var}(\hat\pi_{\text{classic}})\approx\frac{1}{N}\Big(\frac{\pi^2}{2r}\Big)^2\Big[R(r)+r^2\big(\tfrac12-\tfrac{4}{\pi^2}\big)\Big]\;}$$

展开括号内第二项：$\big(\frac{\pi^2}{2r}\big)^2 r^2\big(\frac12-\frac{4}{\pi^2}\big)=\frac{\pi^4}{4}\big(\frac12-\frac{4}{\pi^2}\big)=\frac{\pi^4}{8}-\pi^2$，**这恰好等于干净估计量的方差常数**（3.3.1 节）。于是得到一个此前文献（在中学层面）少有明确指出的**恒等式**：
$$N\cdot\mathrm{Var}(\hat\pi_{\text{classic}})=\underbrace{\Big(\frac{\pi^2}{2r}\Big)^2 R(r)}_{>0}+\underbrace{\Big(\frac{\pi^4}{8}-\pi^2\Big)}_{=\,N\cdot\mathrm{Var}(\hat\pi_{\text{clean}})}.$$

**定理 3.3（支配定理）.** 在 delta 方法渐近方差的意义下陈述（即比较 $N\to\infty$ 时 $N\cdot\mathrm{Var}(\hat\pi)$ 的极限常数，下同），对一切 $r>0$，
$$\mathrm{Var}(\hat\pi_{\text{classic}})\ \ge\ \mathrm{Var}(\hat\pi_{\text{clean}}),$$
等号仅在 $r\to\infty$ 的极限下趋于成立。
*证明.* 由上面恒等式，两者之差 $=\big(\frac{\pi^2}{2r}\big)^2 R(r)/N>0$（因 $R(r)>0$）。$\square$

**注（渐近意义与有限 $N$ 的技术细节）.** 本节诸方差公式（含定理 3.3）均按 delta 方法的渐近常数理解。严格地说还有一处有限 $N$ 的技术细节：经典估计量在 $C=0$ 时无定义，而 $\mathbb P(C=0)=(1-p)^N>0$（$r\le1$ 时），故其**精确**的有限 $N$ 方差为无穷；但该概率在 $N\ge100$ 时已小于 $10^{-40}$（如 $r=1$：$0.363^{100}\approx10^{-44}$），任何实际实验都不会遇到，且模拟（表 3.1）与渐近理论在 $1.5\sigma$ 内吻合。角度平均估计量不受此影响（$\mathbb P(\bar S=0)=0$，连续分布之和）。

数值验证（$N\cdot$方差常数，脚本输出）：

| $r$ | $R(r)$ | $N\,\mathrm{Var}_{\text{classic}}$ | $N\,\mathrm{Var}_{\text{clean}}$ | 差 $>0$ |
|---|---|---|---|---|
| 0.5 | 0.1933 | 21.137 | 2.307 | ✓ |
| 1.0 | 0.1366 | 5.634 | 2.307 | ✓ |
| 2.0 | 0.1452 | 3.191 | 2.307 | ✓ |
| 5.0 | 0.1530 | 2.456 | 2.307 | ✓ |
| 20.0 | 0.1598 | 2.316 | 2.307 | ✓ |

**结论修正与意义**：一个自然的直觉是"把针做长、一次压多条线，经典法会越来越准甚至反超"。**精确分析否定了这一点**：经典法的方差随 $r$ 增大总体单调下降（精确数值上在 $r\approx4.2,5.2,\dots$ 处存在幅度约 $10^{-4}$ 的微振荡，源于 $R(r)/r^2$ 的小振荡，不影响任何结论），但存在一个不可逾越的下界 $2.307/N$——它正是角度平均法的方差。长针只能无限逼近干净法，永远无法超越。这把 3.3.1 节"干净法与几何参数无关"的结论升级为"**干净法在所有压线计数方案中一致占优**"，是本章最核心的原创性结论。蒙特卡洛模拟（表 3.1、图 3.2）中 $r=10$ 的经验曲线始终贴在干净法理论线上方，与此定理一致。

---

## 3.4  方差缩减技术

对偶、控制变量与分层是蒙特卡洛方差缩减的标准工具（Hammersley & Handscomb, 1964；方法源头见 Metropolis & Ulam, 1949）。本节逐一考察它们在布丰模型中的表现——结论是"两负一正"。

### 3.4.1  对偶采样对干净估计量无效

对偶（antithetic）通常把 $u$ 与 $1-u$ 配对以引入负相关。若对 $\theta$ 配对 $\theta+\pi$，则

$$|\sin(\theta+\pi)|=|-\sin\theta|=|\sin\theta|.$$

两个样本的 $|\sin|$ **完全相同**，完全没有提供新的独立信息。

**引理 3.4.** 对干净估计量，$N$ 个"对偶样本"$(\theta_i,\theta_i+\pi)$ 恒等于 $N/2$ 个独立样本的估计值；即对偶采样**使有效样本量减半**，$\sqrt N\cdot\mathrm{RMSE}$ 反而从 $1.519$ 升至 $\sqrt2\times1.519=2.148$。因此对偶不仅"无增益"，在本估计量上是**严格有害**的。

*证明.* 对偶样本的 $|\sin|$ 序列是两个完全相同的独立子序列的复制，求和 $\sum_{i=1}^{N}|\sin\theta_i|=2\sum_{j=1}^{N/2}|\sin\theta_j|$，故 $\hat\pi=2N/(2\sum_{j=1}^{N/2}|\sin\theta_j|)=2(N/2)/\sum_{j=1}^{N/2}|\sin\theta_j|$，即 $N/2$ 独立样本的干净估计。$\square$

仿真验证见表 3.3：$\mathrm{RMSE}(\text{anti},N)\approx\mathrm{RMSE}(\text{clean},N/2)$，且两个估计量逐点相等（机器精度）。

### 3.4.2  分层采样：从蒙特卡洛到数值积分，再到阿基米德

若角度可主动设计，取确定性等分网格（$N$ 取偶数；奇数 $N$ 只需对最后一格单独处理，不影响结论）

$$\theta_k=\frac{2\pi}{N}\left(k+\frac12\right),\qquad k=0,1,\dots,N-1,$$

则 $\frac1N\sum_k|\sin\theta_k|$ 正是积分 $\mathbb{E}|\sin\theta|=\frac{2}{\pi}$ 的**中点法**逼近。与一般被积函数不同，$|\sin\theta|$ 的网格和可以**精确求闭式**：在 $[0,\pi)$ 上有 $N/2$ 个网格点、间距 $d=2\pi/N$，由恒等式 $\sum_{k=0}^{m-1}\sin\big(a+kd\big)=\frac{\sin^2(md/2)}{\sin(d/2)}$（取 $a=d/2$、$m=N/2$），

$$\sum_{\theta_k\in[0,\pi)}\sin\theta_k=\frac{\sin^2(\pi/2)}{\sin(\pi/N)}=\frac{1}{\sin(\pi/N)},$$

另一半 $[\pi,2\pi)$ 由对称性贡献相同，故 $\sum_{k=0}^{N-1}|\sin\theta_k|=\frac{2}{\sin(\pi/N)}$，代入即得**闭式估计量**

$$\boxed{\;\hat\pi_{\text{strat}}=\frac{2N}{\sum_k|\sin\theta_k|}=N\sin\frac{\pi}{N}\;}$$

它没有方差（完全确定！），Taylor 展开给出误差

$$\hat\pi_{\text{strat}}=\pi-\frac{\pi^3}{6N^2}+O(N^{-4}),$$

即**从下方单调逼近 $\pi$，误差阶 $O(N^{-2})$**，远优于蒙特卡洛的 $O(N^{-1/2})$。

**历史呼应**：$N\sin(\pi/N)$ 恰是**阿基米德割圆术**中单位圆内接正 $2N$ 边形的半周长。也就是说：**把布丰投针的角度设计到最优，得到的正是 2200 年前阿基米德的多边形法**——"最优随机实验"在极限处坍缩为"确定性几何"，这条随机—确定的对偶是本章概念上最漂亮的一站，也为 1.1 节的起点画上闭环：当初那堆"披萨切成的穿心直径"，透过针看正是阿基米德的多边形。数值验证见表 3.5：模拟值与 $N\sin(\pi/N)$ 逐位一致，且与主项 $\pi^3/(6N^2)$ 的偏差符合 $O(N^{-4})$。

### 3.4.3  控制变量法的"循环性"：oracle 增益与 pilot 亏损

经典法交点数 $X_i$ 与 $Z_i=\sin\theta_i$ 强相关，自然想到控制变量 $\hat p_{\text{cv}}=\bar X-\beta(\bar Z-\mu_Z)$，其中 $\mu_Z=\mathbb{E}[\sin\theta]=2/\pi$。

**引理 3.5.** $\mathrm{Cov}(X,\sin\theta)=r\,\mathrm{Var}(\sin\theta)$，故最优系数 $\beta^*=r$，且 oracle（$\mu_Z$ 已知）校正后的单样本方差恰为残余项 $R(r)$：
$$\mathrm{Var}(X)-\beta^{*2}\mathrm{Var}(Z)=\big[R(r)+r^2\mathrm{Var}(\sin\theta)\big]-r^2\mathrm{Var}(\sin\theta)=R(r).$$
*证明.* $\mathrm{Cov}(X,Z)=\mathrm{Cov}(\mathbb{E}[X\mid\theta],Z)=\mathrm{Cov}(r\sin\theta,\sin\theta)=r\,\mathrm{Var}(Z)$。$\square$

$r=1$ 时 $R(1)=2/\pi-1/2\approx0.1366$，而原 $\mathrm{Var}(X)=0.2313$，**oracle 控制变量降方差约 $41\%$**，$\hat\pi$ 的 $\sqrt N\cdot\mathrm{RMSE}$ 从 $2.37$ 降至 $1.84$。

**但这是循环的**：$\mu_Z=2/\pi$ 含待估的 $\pi$。若改为用样本自估 $\mu_Z$（pilot 控制变量），结论反转：

**定理 3.6（pilot 亏损）.** 用独立的前半样本（$m=N/2$）估计 $\mu_Z$、后半样本以 $\beta=r$ 校正，则
$$\mathrm{Var}(\hat p_{\text{pilot}})=\frac{2\,\mathrm{Var}(X)}{N}=2\,\mathrm{Var}(\hat p_{\text{classic}}),$$
即 **RMSE 放大 $\sqrt2$ 倍，是纯亏损**。
*证明.* 前、后半独立，$\mathrm{Var}(\hat p_{\text{pilot}})=\frac1m[\mathrm{Var}(X)-2r\mathrm{Cov}(X,Z)+r^2\mathrm{Var}(Z)]+\frac{r^2}{m}\mathrm{Var}(Z)$。代入 $\mathrm{Cov}(X,Z)=r\mathrm{Var}(Z)$，前括号化为 $\mathrm{Var}(X)-r^2\mathrm{Var}(Z)$，与末项 $\frac{r^2}{m}\mathrm{Var}(Z)$ 相加得 $\frac{\mathrm{Var}(X)}{m}=\frac{2\mathrm{Var}(X)}{N}$。$\square$

模拟印证（主脚本，$N=5\times10^4$、$R=1000$ 独立重复）：$r=1,2,5$ 时 pilot/plain 的 RMSE 比为 $1.48,\,1.41,\,1.44$，在蒙特卡洛噪声内贴近理论值 $\sqrt2\approx1.414$。

**方法论结论**：布丰-$\pi$ 估计中，控制变量"要么依赖已知的 $2/\pi$（循环），要么自估净亏损"。这不是失败，而是一个**清晰的负面定理**——它把全部方差优化空间收敛到"角度平均 + 分层"这一唯一有效路径，与支配定理 3.3 形成合力。

---

## 3.5  数值实验

实验设置：取 $d=1$，$N\in\{100,300,10^3,3\cdot10^3,10^4,3\cdot10^4,10^5\}$；逐 $N$ 扫描与图 3.1、图 3.2 使用 $R=300$ 次独立重复，表 3.1 的汇总使用 $R=5000$ 次以压低 RMSE 估计自身的噪声。随机种子固定，全部结果可一键复现。交点计数用精确公式 $X=\lfloor y+h\rfloor-\lfloor y-h\rfloor$（$y$ 为针中心垂直坐标、$h=\tfrac12 r|\sin\theta|$ 为半跨度），对任意 $r$ 无任何近似。所有理论线均由 3.3 节**精确**公式（引理 3.2 + delta 方法）给出，不再是 Poisson 近似。

### 表 3.1  缩放 RMSE $\sqrt N\cdot\mathrm{RMSE}$：经验（$N=10^5$，$R=5000$）对照精确理论

| 估计量 | 经验值 | 精确理论 | 相对偏差 | $\sqrt N\cdot$bias |
|---|---|---|---|---|
| clean（角度平均） | 1.530 ± 0.015 | 1.519 | $+0.7\%$ | $+0.02$ |
| classic $r=0.5$ | 4.529 ± 0.046 | 4.597 | $-1.5\%$ | $+0.05$ |
| classic $r=1.0$ | 2.375 ± 0.023 | 2.374 | $+0.1\%$ | $+0.04$ |
| classic $r=2.0$ | 1.783 ± 0.018 | 1.786 | $-0.2\%$ | $-0.03$ |
| classic $r=5.0$ | 1.571 ± 0.015 | 1.567 | $+0.2\%$ | $-0.02$ |
| classic $r=10.0$ | 1.542 ± 0.015 | 1.531 | $+0.7\%$ | $-0.01$ |

所有方法的经验 RMSE 与精确理论在 $1.5\sigma$ 内一致。两类估计量都是比率估计量，有限 $N$ 下有偏（经典法在 $C=0$ 的稀有事件下甚至无定义，见定理 3.3 后的注），其系统偏差为 $O(1/N)$：$\sqrt N\cdot$bias 至多 $0.05$，远小于 RMSE 常数——delta 方法在 $N\ge10^4$ 的适用性得到直接验证。classic 的**精确理论**值均严格 $>$ clean 理论值 1.519，且随 $r$ 增大逼近之——与支配定理 3.3 一致。

### 表 3.2  支配定理的方差差（纯理论恒等式）$N\mathrm{Var}_{\text{classic}}-N\mathrm{Var}_{\text{clean}}=(\frac{\pi^2}{2r})^2R(r)$

| $r$ | $R(r)=\mathbb{E}[\alpha(1-\alpha)]$ | 理论差 $(\frac{\pi^2}{2r})^2R(r)$ | $R(r)\to 1/6$ |
|---|---|---|---|
| 0.5 | 0.1933 | 18.83 |  |
| 1.0 | 0.1366 | 3.327 |  |
| 2.0 | 0.1452 | 0.884 |  |
| 5.0 | 0.1530 | 0.149 |  |
| 20.0 | 0.1598 | 0.0097 | ✓（趋于 0.1667） |

差恒为**正**且随 $r\to\infty$ 衰减到 0（因 $R(r)\to1/6$、系数 $(\frac{\pi^2}{2r})^2\to0$），**印证支配定理 3.3：classic 方差恒高于 clean，长针只能逼近不能反超**。

### 表 3.3  对偶无效性（引理 3.4）：直接演示 $\text{anti}\equiv\text{clean}(N/2)$

| $N$ | $\max\lvert\hat\pi_{\text{anti}}-\hat\pi_{\text{clean},N/2}\rvert$ | $\sqrt N\,\mathrm{RMSE}(\text{anti})$ | 同批 clean$(N/2)$ |
|---|---|---|---|
| 1,000 | $1.3\times10^{-15}$ | 2.129 | 2.129 |
| 10,000 | $0$ | 2.174 | 2.174 |
| 100,000 | $0$ | 2.081 | 2.081 |

对偶估计量与"$N/2$ 独立样本"估计量逐点相等（机器精度，$R=1000$ 同批样本），且 $\sqrt N\,\mathrm{RMSE}$ 处于 $\sqrt2\times1.519=2.148$ 量级——引理 3.4 得证。

### 表 3.4  控制变量 pilot 亏损（定理 3.6）：RMSE 比应为 $\sqrt2$

| $r$ | plain $\sqrt N$·RMSE | pilot $\sqrt N$·RMSE | 比值 | 理论 $\sqrt2$ |
|---|---|---|---|---|
| 1.0 | 2.29 | 3.37 | 1.48 | 1.414 |
| 2.0 | 1.79 | 2.53 | 1.41 | 1.414 |
| 5.0 | 1.55 | 2.23 | 1.44 | 1.414 |

比值在噪声内贴近 $\sqrt2$（$R=1000$ 时比值的标准误约 $3\%$），**pilot 控制变量确实净亏损**。

### 表 3.5  分层闭式 $\hat\pi_{\text{strat}}=N\sin(\pi/N)$ 及误差

| $N$ | 模拟值 | 闭式 $N\sin(\pi/N)$ | 误差 | 主项 $\pi^3/6N^2$ |
|---|---|---|---|---|
| 100 | 3.14107591 | 3.14107591 | $5.167\times10^{-4}$ | $5.168\times10^{-4}$ |
| 1,000 | 3.14158749 | 3.14158749 | $5.168\times10^{-6}$ | $5.168\times10^{-6}$ |
| 10,000 | 3.14159260 | 3.14159260 | $5.168\times10^{-8}$ | $5.168\times10^{-8}$ |
| 100,000 | 3.14159265 | 3.14159265 | $5.168\times10^{-10}$ | $5.168\times10^{-10}$ |

模拟与闭式**逐位一致**（因估计量本就确定），误差与主项 $\pi^3/6N^2$ 吻合到小数点后 4 位，且 $N$ 每增 10 倍误差缩 100 倍，确认 $O(N^{-2})$。

### 图 3.1  收敛轨迹 / 图 3.2  双对数 RMSE 对照

![图1 收敛轨迹](plot_convergence.png)

![图2 RMSE 对比](plot_variance.png)

图 3.2 说明：各实线为蒙特卡洛经验 RMSE，同色虚线为**精确理论** $N\mathrm{Var}$ 开根；紫色点线为分层法误差，斜率明显更陡（$O(N^{-2})$）。**所有 classic 曲线（任意 $r$）的精确理论虚线都位于 clean 理论线之上**，直观呈现支配定理 3.3。

---

## 3.6  最优实验设计结论

综合理论与模拟，得到四条可直接操作的结论，并按"能否控制角度"分层：

1. **只能随机抛针（真实物理实验）**：无论针长 $r$ 如何，**首选角度平均干净式** $\hat\pi=2N/\sum|\sin\theta_i|$。由支配定理 3.3，它的方差**在所有压线计数方案中一致最优**（$\sqrt N\cdot\mathrm{RMSE}=1.519$），且公式中 $d,L$ 完全消去——它对针长与线距的**测量误差完全不敏感**（经典法把 $d,L$ 的相对误差直接传给 $\hat\pi$，天然存在约 $1\%$ 的精度地板），也不需要判读"压没压线"；其代价是需记录每根针的角度（拍照量角即可），且假设也最少（只需角度均匀，而经典法同时要求位置均匀）。"把针做长会更准"是错觉——长针只能把 classic 方差压到 $1.519$ 附近，永远够不到以下。

2. **想用控制变量再降 classic 方差**：定理 3.6 表明，只要 $\mu_Z=2/\pi$ 需要从数据自估（诚实情形），pilot 控制变量必然亏损 $\sqrt2$ 倍。故**放弃控制变量这条路**。

3. **角度可主动设计（旋转台 / 计算机）**：直接采用**分层等分网格**，得闭式 $\hat\pi_{\text{strat}}=N\sin(\pi/N)$，误差 $-\pi^3/(6N^2)$，收敛阶 $O(N^{-2})$，是全部方案中效率最高者——且它恰为阿基米德割圆术。

4. **要极致精度且可确定性计算**：对 $N\sin(\pi/N)$ 做 Richardson 外推 $\hat\pi_R=\frac{4\hat\pi_{2N}-\hat\pi_N}{3}$（消去 $N^{-2}$ 主误差项）可加速到 $O(N^{-4})$。实测：$N=100$ 时误差从 $5.17\times10^{-4}$ 降到 $6.4\times10^{-9}$（约 5 个数量级），$N=10^4$ 时达到双精度机器极限。作为展望。

5. **能用正交网格就用网格**：加一组垂直线（成本是画线，不是扔针），计数估计的地板从 $2.307/N$ 降到 $0.0943/N$（方差 24.5 倍、RMSE 5 倍）。网格计数仍被其内含的干净式支配（定理 3.13），结论 1 的逻辑不变。可设计角度时用偏移 $\delta_\pm=(1\pm1/\sqrt3)/2$ 取代中点（命题 3.15），免费得到 $O(N^{-4})$。

一句话：**"最优布丰实验"的答案高度集中——随机投针就角度平均，可控角度就分层网格（=割圆术），控制变量在此模型中无用。**

---

## 3.7  交点数的精确分布与估计的最优性

第 3.3 节把交点数算到了二阶矩，但那只是分布的部分信息。本节给出**完整的分布刻画**，并由此得到两个此前（在中学层面）未被系统研究的结论：交点数存在"欠分散→过分散"的相变；角度平均估计量恰好落在信息论下界上。

**引理 3.7（条件两点分布）.** 固定针与水平线夹角 $\theta$，令 $a=r\sin\theta$、$m=\lfloor a\rfloor$、$f=\{a\}=a-m$（小数部分）。则交点数 $X$ 满足

$$X\mid\theta \;=\; m+\mathrm{Bernoulli}(f),$$

即 $\mathbb P(X=m\mid\theta)=1-f$，$\mathbb P(X=m+1\mid\theta)=f$。

**证明.** 针中心沿垂直于线方向的绝对坐标 $x_0$ 在 $[0,d)$ 上均匀。以 $d$ 为单位，针的半跨度为 $a/2$，故交点数 $X=\lfloor x_0+\tfrac a2\rfloor-\lceil x_0-\tfrac a2\rceil+1$。区间 $[x_0-\tfrac a2,\,x_0+\tfrac a2]$ 的长度恰为 $a$；当 $x_0$ 扫过 $[0,d)$ 时，跨越的整数格线数只取两个相邻整数 $m$ 与 $m+1$，其中取 $m+1$ 的概率恰为小数部分 $f$。$\blacksquare$

**推论 3.8（无条件 PMF 的闭式）.** 对 $\theta\sim U(0,\pi/2)$（密度 $\tfrac2\pi$），

$$P(X=k)=\frac{2}{\pi}\int_0^{\pi/2}\Big[\mathbf1\{m=k\}(1-f)+\mathbf1\{m=k-1\}\,f\Big]\,d\theta.$$

**定理 3.9（过分散相变）.** 交点数的方差有精确分解

$$\mathrm{Var}(X)=\mathbb E\big[f(1-f)\big]+\mathrm{Var}(a),$$

其中诸期望对 $\theta\sim U(0,\pi/2)$ 取。存在**唯一临界值** $r_*\approx 6.440$：当 $r<r_*$ 时 $\mathrm{Var}(X)<\mathbb E[X]$（欠分散）；当 $r>r_*$ 时 $\mathrm{Var}(X)>\mathbb E[X]$（过分散），且

$$\frac{\mathrm{Var}(X)}{\mathbb E[X]}\;\xrightarrow{\;r\to\infty\;}\;\frac{\pi}{2}\Big(\frac12-\frac{4}{\pi^2}\Big)\,r\;\approx\;0.14878\,r\;\to\;\infty.$$

主导项来自 $\mathrm{Var}(a)=r^2\,\mathrm{Var}(\sin\theta)=r^2(\tfrac12-\tfrac{4}{\pi^2})$，而 $\mathbb E[f(1-f)]\to\tfrac16$ 仅为常数。

关于唯一性：$r\le 1$ 时由二项分布解析地有 $\mathrm{Var}(X)/\mathbb E[X]=1-p=1-\tfrac{2r}{\pi}<1$，恒欠分散；对 $r>1$，对分散度 $D(r)=\mathrm{Var}(X)/\mathbb E[X]$ 在 $r\in[10^{-2},10^{4}]$ 上的高精度数值扫描（脚本 `verify_final.py`，6001 点）显示 $D(r)-1$ 恰好变号一次，二分法精化得 $r_*=6.4403$。

**推论 3.10.** 经典的 Poisson 近似（要求 $\mathrm{Var}=\mathbb E[X]$）**只在 $r=r_*$ 一点成立**；对 $r>r_*$ 的真实分布严重过分散，泊松近似系统性地低估方差——这从分布层面解释并超越了第 3.3.3 节的精确方差公式。数值验证（$3\times10^6$ 样本，脚本 `verify_final.py`）：$r=5$ 时 $\mathrm{Var}(X)=2.521<\mathbb E[X]=3.183$（欠分散），$r=10$ 时 $\mathrm{Var}(X)=9.629>\mathbb E[X]=6.366$（过分散）；闭式 PMF（推论 3.8）与经验频率的总变差距离分别为 $2.2\times10^{-4}$ 与 $5.7\times10^{-4}$。

![图 3.4 分散度比与唯一相变](plot_phase.png)

图 3.4：由引理 3.7 的精确式给出的分散度比 $\mathrm{Var}(X)/\mathbb E[X]$ 只穿越 $1$ 一次，在 $r_*\approx6.44$ 处（脚本 `make_paper_figures.py`，闭式曲线）。$r<r_*$ 时欠分散、Poisson 近似高估方差，$r>r_*$ 时过分散、Poisson 低估方差，故该近似仅在一点成立。$r\approx2$ 附近的小振荡来自 $R(r)$ 中的小数部分，不影响穿越。

**定理 3.11（有效估计与信息下界）.** 设 $Z=|\sin\theta|$、$\mu=\mathbb E Z=\tfrac2\pi$。考虑"对角度分布的一切扰动保持无偏"的稳健估计类：即估计量 $T=T(Z_1,\dots,Z_N)$ 满足对**任意**角度分布 $F$ 都有 $\mathbb E_F[T]=\mathbb E_F[Z]$。在此类中，样本均值 $\bar Z=\tfrac1N\sum_i Z_i$ 是**唯一的最小方差无偏估计**，其方差

$$\mathrm{Var}(\bar Z)=\frac{\mathrm{Var}(Z)}{N}=\frac{\tfrac12-\tfrac{4}{\pi^2}}{N}\approx\frac{0.094715}{N}$$

同时达到 Cramér–Rao 下界（把 $F$ 嵌入平移子模型即得 Fisher 信息 $I(\mu)=1/\mathrm{Var}(Z)$）。

*证明.* 先用 Rao–Blackwell：记 $\mathcal{M}$ 为样本多重集（次序统计量），$T_{\mathrm{RB}}=\mathbb E[T\mid\mathcal{M}]$，则 $\mathrm{Var}(T)\ge\mathrm{Var}(T_{\mathrm{RB}})$，故只需证 $T_{\mathrm{RB}}=\bar Z$。任取支撑在有限集 $\{z_1,\dots,z_m\}$ 上的分布 $F$，权重 $p_1,\dots,p_m$。按样本中各值的计数控向量 $c=(c_1,\dots,c_m)$（$\sum c_i=N$，$c$ 唯一确定多重集）分组，无偏性 $\mathbb E_F[T]=\sum_i p_iz_i$ 可写为

$$\sum_{c}\,W(c)\,\prod_i p_i^{\,c_i}=\sum_i p_iz_i,\qquad W(c)=\mathbb E[T\mid c],$$

且要求其对单纯形上一切 $(p_1,\dots,p_m)$ 成立。诸单项式 $\prod_i p_i^{c_i}$ 在单纯形上线性无关，比较系数即得：对每个计数向量 $c$，$W(c)$ 恰等于该多重集的算术平均——即 $T_{\mathrm{RB}}=\bar Z$。$\blacksquare$

**注.** 若允许"假设角度分布已知均匀"，则常量 $2/\pi$ 是零方差的"估计"——但这正是要估计 $\pi$ 本身，属循环论证；稳健无偏性要求恰好排除了这类空门。于是由 delta 方法，$\hat\pi_{\mathrm{clean}}=2/\bar Z$ 的方差常数 $2.307/N$ 是"从角度序列估 $\pi$"这一类问题内可达的**最优下界**——支配定理 3.3 说的是"相对最优"，本定理把它加强为"绝对最优"。数值验证（$N=10^5$、$3000$ 次重复）：$N\cdot\mathrm{Var}(\bar Z)$ 经验值 $0.0971$，与理论 $0.0947$ 在蒙特卡洛误差（$\pm2.6\%$）内一致。

---

## 3.8  正交网格与设计原理：Buffon–Laplace 完整解与偏移族闭式

前七节都在"一族平行线"上做文章。本节兑现两件事：把框架推广到**正交网格**（Buffon–Laplace 情形，5.2 旧版列为"留待研究"），以及回答一个设计问题——**可主动设计角度时，中点网格（阿基米德）就是最优设计吗？** 答案是否定的，而且两者都有闭式。

**网格模型.** 叠加两组间距都为 $d$、互相垂直的平行线。取 $d=1$，针中心的两坐标 $(y_v,y_h)$ 在 $[0,1)^2$ 上独立均匀；竖直族是否被压只取决于 $y_v$、水平族只取决于 $y_h$，故**给定 $\theta$ 时两族交点数条件独立**。记 $s=|\sin\theta|$、$c=|\cos\theta|$、$r=L/d$。

**引理 3.12（网格两点律）.** 给定 $\theta$，两族交点数 $X_v,X_h$ 分别服从引理 3.7 的两点律：
$$X_v = m_v+\mathrm{Bernoulli}(\{rs\}),\qquad X_h = m_h+\mathrm{Bernoulli}(\{rc\}),$$
且条件独立。于是 $\mathbb E[X]=4r/\pi$，且
$$\mathrm{Var}(X)=2R(r)+r^2\,\mathrm{Var}(s+c),\qquad \mathrm{Var}(s+c)=1+\frac{2}{\pi}-\frac{16}{\pi^{2}}.$$
*证明.* 与引理 3.7、3.2 逐行相同（两坐标独立 → 两项 $R(r)$ 相加；$\mathrm{Var}(\sin)+\mathrm{Var}(\cos)=r^2\mathrm{Var}(s+c)$）。$(s+c)^2=1+|\sin 2\theta|$ 且 $\mathbb E|\sin 2\theta|=2/\pi$，$\mathbb E(s+c)=4/\pi$，得 $\mathrm{Var}(s+c)=1+2/\pi-16/\pi^2\approx0.01548$。$\blacksquare$

**定理 3.13（网格恒等式与双重支配）.** 以计数估计 $\hat\pi_{\text{grid}}=4r/\bar X$，以"网格干净式" $\hat\pi_{\text{grid}}^{\dagger}=4/(\overline{s+c})$，则 delta 方法渐近常数满足
$$N\,\mathrm{Var}(\hat\pi_{\text{grid}})\;=\;\underbrace{\Big(\frac{\pi^{2}}{4r}\Big)^{2}\!\cdot 2R(r)}_{>0}\;+\;\underbrace{\frac{\pi^{4}}{16}\Big(1+\frac{2}{\pi}-\frac{16}{\pi^{2}}\Big)}_{=\,N\mathrm{Var}(\hat\pi_{\text{grid}}^{\dagger})\,=\,0.0943}.$$

**推论 3.14（24.5 倍地板，与定理 3.11 相容）.** 网格把"计数法可达的下界"从单线的 $2.3065/N$ 压到 $0.0943/N$：**方差改善 24.5 倍，RMSE 改善约 4.95 倍**。这与定理 3.11 不矛盾：3.11 限定在"只观测角度"的类中，而网格计数泄露了额外信息——"哪一族被压"联合携带了 $\theta$ 与位置 $(y_v,y_h)$ 的信息；且 $s+c\in[1,\sqrt2]$ 的涨落本就比 $|s|$ 小一个量级。结构上完全平行于定理 3.3：**网格计数法仍被它自己内含的角度估计量支配**，只能逼近、不能反超。数值对比（$N\mathrm{Var}$ 常数与 $N=10^5$、$R=1000$ 模拟，脚本 `grid_and_design.py`，种子 20260915）：

### 表 3.6  网格 vs 单线：渐近常数与模拟

| $r$ | $N\mathrm{Var}_{\text{grid}}$ | 理论 $\sqrt{N\mathrm{Var}}$ | 模拟 $\sqrt N$·RMSE | $N\mathrm{Var}_{\text{line}}$ | grid/line |
|---|---|---|---|---|---|
| 1.0 | 1.758 | 1.326 | 1.313 (−1.0%) | 5.634 | 0.31 |
| 2.0 | 0.536 | 0.732 | 0.725 (−1.1%) | 3.191 | 0.17 |
| 5.0 | 0.169 | 0.411 | 0.401 (−2.4%) | 2.456 | 0.07 |
| 10.0 | 0.113 | 0.337 | — | 2.345 | 0.05 |
| $r\to\infty$ | 0.0943 | 0.307 | 0.303（干净式） | 2.3065 | — |

（网格在所有测试 $r$ 上严格优于单线计数与单线干净式；一般 $r$ 的单调比较我们数值验证、不声称定理。）

**命题 3.15（偏移族闭式与中点非最优）.** 取可设计网格 $\theta_k=2\pi(k+\delta)/N$（$N$ 偶，$0\le\delta<1$）。则对 $|\sin\theta|$ 的网格和存在**闭式**
$$\hat\pi(\delta)=\frac{N\sin(\pi/N)}{\cos\big(\pi(2\delta-1)/N\big)},\qquad
\hat\pi(\delta)-\pi=\frac{\pi^{3}}{N^{2}}\Big(\frac{(2\delta-1)^{2}}{2}-\frac{1}{6}\Big)+O(N^{-4}),$$
*证明.* 在 $[0,\pi)$ 上用正弦等差和恒等式（$\S$3.4.2 同型）得 $\sum|\sin\theta_k|=\tfrac{2}{\sin(\pi/N)}\cos\!\big(\tfrac{\pi(2\delta-1)}{N}\big)$，倒数即得闭式；两项 Taylor 相乘展开得误差式。$\blacksquare$

于是：(i) 两个**特殊偏移** $\delta_\pm=\frac12\big(1\pm1/\sqrt3\big)$ 精确对消 $N^{-2}$ 首项，$\hat\pi(\delta_\pm)-\pi=+\dfrac{\pi^{5}}{270\,N^{4}}+O(N^{-6})$——**中点网格 $\delta=1/2$ 并不是最优设计**；(ii) 端点对齐 $\delta=0$ 的误差恰为中点的 2 倍且反号（$+\pi^3/3N^2$）。数值验证（闭式与网格和逐点一致到 $10^{-12}$）：

### 表 3.7  偏移族误差：$\delta_\pm$ 达到 $O(N^{-4})$

| $N$ | $\delta=0$ | $\delta=1/2$ | $\delta_\pm$ | 理论 $\pi^3/3N^2$ | $\pi^3/6N^2$ | $\pi^5/270N^4$ |
|---|---|---|---|---|---|---|
| 100 | $1.034\times10^{-3}$ | $5.167\times10^{-4}$ | $1.134\times10^{-8}$ | $1.034\times10^{-3}$ | $5.168\times10^{-4}$ | $1.133\times10^{-8}$ |
| 1,000 | $1.034\times10^{-5}$ | $5.168\times10^{-6}$ | $1.133\times10^{-12}$ | $1.034\times10^{-5}$ | $5.168\times10^{-6}$ | $1.133\times10^{-12}$ |
| 10,000 | $1.034\times10^{-7}$ | $5.168\times10^{-8}$ | $4.4\times10^{-16}{}^{*}$ | $1.034\times10^{-7}$ | $5.168\times10^{-8}$ | $1.133\times10^{-16}$ |

（$^*$ 真值已达双精度极限之下，显示值即机器精度。$N$ 每乘 10，$\delta_\pm$ 误差缩小 $10^4$ 倍——确认 $O(N^{-4})$。）

**注.** 最优偏移 $\pm1/\sqrt3$ 恰为区间两点 Gauss–Legendre 规则的归一化节点位置；此处对消是周期性网格和的初等事实，我们只声明在"均匀偏移网格"这一设计类内的结论（其闭式、首项对消与 $O(N^{-4})$ 阶），不对外做更强断言。与 3.4.2 合观：**"最优随机实验"的极限并非单个常数（阿基米德中点），而是一族设计；真正的布丰设计最优是偏移 $\delta_\pm$。**

**命题 3.16（该设计类内的完整刻画——唯一性与符号行为）.** 仍记 $e_N(\delta)=\hat\pi(\delta)-\pi$，其首项系数 $c(\delta)=\pi^{3}\big[(2\delta-1)^{2}/2-1/6\big]$。则对 $0\le\delta<1$：

1. **唯一最优**：$c(\delta)=0\iff |2\delta-1|=1/\sqrt3\iff\delta=\delta_\pm$；由于 $c$ 是 $(2\delta-1)^2$ 的一次函数，根恰有两个——**$\delta_\pm$ 是均匀偏移类中唯一使误差为 $o(N^{-2})$（事实上 $O(N^{-4})$）的设计**；
2. **符号分区**：$|2\delta-1|<1/\sqrt3$（即 $\delta\in(\delta_-,\delta_+)$）时 $c(\delta)<0$，误差从**下方**逼近；$|2\delta-1|>1/\sqrt3$ 时 $c(\delta)>0$，从**上方**逼近；
3. **中点的角色**：$\delta=1/2$ 位于"从下方"区间的正中，是该区间内 $|c|$ 最大的偏移（$|c|=\pi^{3}/6$，端点处降为 0）——中点因此是"永不超调"的最保守设计，而非最快设计。

*证明.* (1)(2) 由 $c(\delta)$ 关于 $(2\delta-1)^2$ 线性即得；(3) 代入 $\delta=1/2$。$\blacksquare$

一句话：**阿基米德中点网格赢在"稳"（不超调），高斯偏移 $\delta_\pm$ 赢在"快"（$O(N^{-4})$）；两者把 $[0,1)$ 的偏移轴分成了三个语义区。**

![图 3.3 全文结果一览：方差阶梯与设计族收敛谱](plot_ladder.png)

图 3.3：左为"方差阶梯"——各方案的渐近 $\sqrt N\cdot\mathrm{RMSE}$ 常数（定理由支配到网格：$8.22\to4.60\to2.37$ 单线计数，$1.519$ 单线干净式，$0.307$ 网格地板，定理 3.3 与推论 3.14）；右为"设计族收敛谱"——偏移 $\delta$ 从 $O(N^{-2})$（含阿基米德中点）到 $\delta_\pm$ 的 $O(N^{-4})$（命题 3.15、3.16），与随机投针 $O(N^{-1/2})$ 地板对比。两图共同回答本论文的问题：**投针实验最多能有多准？**

![图 3.5 阿基米德中点与高斯偏移](plot_offset.png)

图 3.5：偏移族闭式误差 $|\hat\pi-\pi|$ 对角向分层数 $N$（脚本 `make_paper_figures.py`）。阿基米德中点 $\delta=1/2$ 遵循 $\pi^3/(6N^2)$，而高斯偏移 $\delta_\pm=(1\pm1/\sqrt3)/2$ 精确消去首项、以 $O(N^{-4})$ 下降，到 $N\approx128$ 时已领先三个数量级。中点是最自然的设计，但不是最优的。

---

## 3.9  各向异性投放：系统偏差、不可辨识性与修正估计量

3.1–3.8 全部建立在一个隐含假设上：针的取向 $\theta$ 在 $[0,2\pi)$ 上**均匀**。真实投放几乎必然不满足——手扔针带动作惯性（总朝某个舒适角度出手），"针"若是材料中的纤维切片，其取向分布更是天然各向异性。本节回答三个递进的问题：**偏多少？哪些偏"看得见"？能否修正？**（数值验证：`anisotropy_bias.py`、`anisotropy_grid.py`，种子 20261009。）

**设定.** 设针取向具有密度 $f$（以线族方向为参考轴），$f>0$、$\int_0^{2\pi}f=1$。记关键泛函 $\mu_f=\mathbb E_f|\sin\theta|$。均匀分布给出 $\mu_u=2/\pi$，而两个 $\pi$ 估计量——单线计数 $\hat\pi=2r/\bar I$ 与角度干净式 $\hat\pi^\dagger=2/\overline{|\sin\theta|}$——在 3.1–3.2 节的推导中都只用到了 $\mathbb E[I]=r\,\mu_f$ 与 $\mathbb E|\sin\theta|=\mu_f$。于是立得：

**定理 3.17（各向异性共同偏差）.** 若 $\theta\sim f$，则单线计数与角度干净式依概率收敛到同一极限
$$\hat\pi\;\xrightarrow{p}\;\frac{2}{\mu_f},\qquad \frac{\hat\pi-\pi}{\pi}\;\to\;\frac{\mu_u}{\mu_f}-1 .$$
两类估计量**同时**产生系统偏差，且大小完全相同——角度信息不提供任何庇护。*证明.* 强大数定律给出 $\bar I\to r\mu_f$、$\overline{|\sin\theta|}\to\mu_f$，除以真值 $\pi=2/\mu_u$ 即得。$\blacksquare$

**Fourier 刻画.** $|\sin\theta|$ 是偶函数、以 $\pi$ 为周期，其展开
$$|\sin\theta|=\frac2\pi-\frac4\pi\sum_{m\ge1}\frac{\cos 2m\theta}{4m^2-1}$$
逐项取期望（一致收敛保证可行）得

**引理 3.18（偏差的谐波刻画）.** 记 $\mu_{2m}=\mathbb E_f[\cos 2m\theta]$，则
$$\mu_f=\frac2\pi-\frac4\pi\sum_{m\ge1}\frac{\mu_{2m}}{4m^2-1},$$
即相对偏差 $=\dfrac{2}{\pi\mu_f}-1=2\displaystyle\sum_{m\ge1}\frac{\mu_{2m}}{4m^2-1}+O(\|\mu_{2m}\|^2)$：**只有偶次余弦谐波贡献偏差，且权重按 $1/(4m^2-1)$ 衰减**——$\cos2\theta$ 型投放偏好的效应是 $\cos4\theta$ 型的 5 倍。

![图 3.6 偶次谐波造成的各向异性偏差](plot_aniso.png)

图 3.6：$\hat\pi$ 的相对偏差对 $c=\mu_2=\mathbb E_f[\cos2\theta]$（即 $f\propto1+2c\cos2\theta$）的曲线，来自引理 3.18 的闭式（脚本 `make_paper_figures.py`）。$10\%$ 的一阶余弦矩已使估计偏移约 $7\%$，加入二次谐波只轻微改变斜率，印证 $1/(4m^2-1)$ 的权重衰减。偏差对 $c$ 是奇函数：偏向平行于线与偏向垂直方向，失真方向相反。

**定理 3.19（不可辨识性）.** 从压线数据（以及压线与角度的任何联合分布）**只能恢复 $f$ 的偶次余弦部分** $\{\mu_{2m}\}_{m\ge1}$；两个偶次余弦系数相同的取向密度给出完全相同的交点分布。特别地，奇次谐波与全部正弦项**原则上不可见**。
*证明.* $\mu_f$ 只通过 $\mu_{2m}=\int f\cos2m\theta$ 依赖 $f$（上式逐项取期望即得），而 $|\sin\theta|$ 的 Fourier 级数不含奇次与正弦项；故 $f_1-f_2$ 与全部 $\cos2m\theta$ 正交时两实验不可区分。$\blacksquare$

这是坏消息里的好消息：**偏差源被压缩到可枚举的一列系数上**，而它们恰好能从记录的角度样本直接估计（$\hat\mu_{2m}=\overline{\cos2m\theta}$）——于是修正可行：

**定理 3.20（修正估计量）.** 记 $\hat\mu_{2m}=\overline{\cos 2m\theta}$（对记录的投针角度取样本均值），定义
$$\hat\pi_{\rm corr}=\frac{2}{\ \overline{|\sin\theta|}+\dfrac{4}{3\pi}\,\hat\mu_{2}+\dfrac{4}{15\pi}\,\hat\mu_{4}\ } .$$
若 $f$ 的偶次谐波在 $m>M$ 处为零，则截断于 $m\le M$ 的 $\hat\pi_{\rm corr}$ **相合**；一般情形残余偏差为 $-\tfrac4\pi\sum_{m>M}\mu_{2m}/(4m^2-1)$ 的高阶小量。*证明.* 分母是 $\mu_f=\tfrac2\pi-\tfrac4\pi\sum_{m\ge1}\mu_{2m}/(4m^2-1)$ 的截断样本版本，由大数定律依概率收敛到该截断式；当 $f$ 的偶次谐波止于 $m\le M$ 时它就是 $\mu_f$ 本身，连续性给出相合。$\blacksquare$

### 表 3.8  各向异性投放：$\mu_f$ 与两估计量的共同系统偏差

| $f(\theta)-\tfrac{1}{2\pi}$ | $\mu_f$（理论） | 相对偏差（理论） | 相对偏差（模拟） |
|---|---|---|---|
| 均匀 | 0.636620 | — | $+0.07\%$ |
| $+0.02\cos\theta$（奇） | 0.636620 | 0（不可见） | $+0.04\%$ |
| $+0.02\cos3\theta$（奇） | 0.636620 | 0（不可见） | $+0.09\%$ |
| $+0.02\cos2\theta$ | 0.609953 | $\bm{+4.37\%}$ | $+4.38\%$ |
| $-0.02\cos2\theta$ | 0.663286 | $-4.02\%$ | $-4.02\%$ |
| $+0.02\cos4\theta$ | 0.631286 | $+0.85\%$ | $+0.86\%$ |
| $+0.04\cos2\theta$ | 0.583286 | $\bm{+9.14\%}$ | $+9.16\%$ |
| $+0.02\cos2\theta+0.015\cos4\theta$ | 0.605953 | $+5.06\%$ | $+5.18\%$ |

（单线计数与角度干净式给出**同一**偏差列——定理 3.17。奇次扰动三个案例的模拟偏差都在蒙特卡洛噪声内：不可辨识性不是近似，是精确的。）

### 表 3.9  修正估计量：$\hat\pi_{\rm corr}=\dfrac{2}{\ \overline{|\sin\theta|}+\tfrac{4}{3\pi}\overline{\cos2\theta}+\tfrac{4}{15\pi}\overline{\cos4\theta}\ }$

| $f(\theta)-\tfrac{1}{2\pi}$ | 原始偏差 | 修正后（只修 $\cos2\theta$） | 修正后（含 $\cos4\theta$） |
|---|---|---|---|
| 均匀 | $+0.07\%$ | $-0.001\%$ | $-0.003\%$ |
| $+0.02\cos\theta$（奇） | $+0.04\%$ | $+0.02\%$ | $+0.003\%$ |
| $+0.02\cos3\theta$（奇） | $+0.09\%$ | $-0.010\%$ | $-0.002\%$ |
| $+0.02\cos2\theta$ | $+4.38\%$ | $+0.010\%$ | $+0.002\%$ |
| $-0.02\cos2\theta$ | $-4.02\%$ | $-0.005\%$ | $-0.003\%$ |
| $+0.04\cos2\theta$ | $+9.16\%$ | $-0.020\%$ | $+0.007\%$ |
| $+0.02\cos2\theta+0.015\cos4\theta$ | $+5.18\%$ | $+0.64\%$ | $\bm{+0.003\%}$ |

（只修 $\cos2\theta$ 项时，$\cos4\theta$ 型投放仍残留 0.87% 偏差——第 $m$ 项按 $1/(4m^2-1)$ 衰减但不会消失；补上 $\cos4\theta$ 项后全部测试分布回到 $10^{-2}\%$ 量级。对纯 $\cos2\theta$ 扰动，修正在期望中**精确**抵消偏差。代价：需要记录每根针的角度——用掉了干净法"免记角度"的便利。）

**命题 3.21（正交网格对一阶各向异性免疫）.** 在 3.8 节网格设置下改取 $\theta\sim f$，则
$$\mu_{\sin}+\mu_{\cos}=\frac4\pi-\frac8\pi\sum_{j\ge1}\frac{\mu_{4j}}{16j^2-1},\qquad \hat\pi_{\rm grid}=\frac{4}{\overline{|\sin\theta|}+\overline{|\cos\theta|}} .$$
特别地，一阶各向异性 $\mu_2$ 在期望中**精确抵消**；$\mu_4$ 的灵敏度加倍（权重 $8/15\pi$），但 $1/15$ 的谐波权重使其实际影响仍小（$\cos4\theta$ 扰动 $0.02$ 仅致 $+1.0\%$）。
*证明.* $\mathbb E_f|\cos\theta|=\mathbb E_f|\sin(\theta+\pi/2)|$，对平移后的分布用同一展开，其偶次系数为 $(-1)^m\mu_{2m}$；相加时 $m$ 奇的项带系数 $1+(-1)^m=0$，$m=2j$ 的项系数加倍。$\blacksquare$

蒙特卡洛（$N=6\times10^5$）：$\cos2\theta$ 型投放下单线偏差 $+4.38\%/-4.02\%/+9.16\%$（$c=+0.02,-0.02,+0.04$），网格版依次仅 $+0.17\%/-0.004\%/+0.05\%$。**网格的优越性由此多出一重结构含义：它不只在方差上胜出（推论 3.14），还对最常见的投放各向异性结构性免疫。**

**注（历史回响）.** Lazzarini（1901）那"过于精确"的 $\hat\pi=3.1415929$ 通常被归因于可选停止或数据挑选（Gridgeman，1960；Badger，1994）。定理 3.17 给出了另一种机制的定量上界：对 $f(\theta)=(1+a_2\cos2\theta)/(2\pi)$ 相对偏差约为 $a_2/3$，若要复现与 $\pi$ 的六位小数吻合需 $|a_2|\approx2.4\times10^{-7}$。如此微小的方向偏好远不如可选停止可信，此处仅作定量界限记录。

一句话：**均匀性不是免费的——但它的代价可以被精确计价（定理 3.17），且大部分可以赎回（定理 3.20 与命题 3.21）。**

### 3.9.1  锁死朝向：扔飞镖与它唯一无偏的角度

表 3.8 考察的是围绕均匀分布的小扰动。另一个极端是**锁死朝向** $f=\delta_\alpha$：针相对线族始终保持固定角度 $\alpha$。这正是"扔飞镖"实验，针的轴线沿着投掷者的视线方向，也是立体学中固定方向探针的二维对应（4.3 节）。

**命题 3.22（锁死朝向估计与其唯一无偏角）**. 若 $\theta\equiv\alpha$ 是确定的，则 $\mu_f=|\sin\alpha|$，两类估计量都满足
$$\hat\pi\;\xrightarrow{p}\;\frac{2}{|\sin\alpha|},$$
且该极限与针长比 $r=L/d$ 无关。相对偏差为 $\dfrac{2}{\pi|\sin\alpha|}-1$，在 $(0,\pi/2)$ 上有且仅有一个无偏角
$$\alpha^*=\arcsin\frac2\pi\approx39.5402^\circ .$$
*证明.* $\mu_{\delta_\alpha}=|\sin\alpha|$，代入定理 3.17。无偏要求 $|\sin\alpha|=\mu_u=2/\pi$，在 $(0,\pi/2)$ 上唯一解为 $\alpha^*$。极限与 $r$ 无关，因为交叉概率 $r|\sin\alpha|$ 与估计量中的因子 $r$ 相消。$\blacksquare$

### 表 3.10  锁死朝向：$\hat\pi=2/|\sin\alpha|$ 及其偏差（$N=2\times10^6$，脚本 `fixed_orientation.py`，种子 20261213）

| $\alpha$ | $\lvert\sin\alpha\rvert$ | $\hat\pi$（理论） | $\hat\pi$（蒙特卡洛） | 相对偏差（理论） |
|---|---|---|---|---|
| $5^\circ$ | 0.087156 | 22.9474 | 22.9976 | $+632.0\%$ |
| $10^\circ$ | 0.173648 | 11.5175 | 11.5314 | $+267.1\%$ |
| $20^\circ$ | 0.342020 | 5.8476 | 5.8465 | $+86.1\%$ |
| $30^\circ$ | 0.500000 | 4.0000 | 4.0001 | $+27.3\%$ |
| $\alpha^*=39.5402^\circ$ | 0.636620 | 3.14159 | 3.14313 | $0$ |
| $45^\circ$ | 0.707107 | 2.8284 | 2.8298 | $-9.9\%$ |
| $60^\circ$ | 0.866025 | 2.3094 | 2.3095 | $-26.5\%$ |
| $90^\circ$ | 1.000000 | 2.0000 | 1.9992 | $-36.3\%$ |

最直觉的投法反而最糟：把针垂直于线握住（$\alpha=90^\circ$，交点最多）时估计值恰为 $2$，低估 $36\%$。无偏角 $\alpha^*\approx39.54^\circ$ 不是设计选择，而是一个补偿点：单一锁死方向在此恰好复现了均匀投放的 $|\sin\theta|$ 均值。它与 3.8 节的高斯偏移 $\delta_\pm$ 属于同一类"特殊值"。

![图 3.7 锁死朝向估计量与唯一无偏角](plot_dart.png)

图 3.7：锁死朝向估计量 $\hat\pi=2/|\sin\alpha|$ 的对数曲线（脚本 `make_paper_figures.py`）。它只在 $\alpha^*=\arcsin(2/\pi)\approx39.54^\circ$ 处穿越真值 $\pi$，此处斜程放大 $m=1/\sin\alpha^*$ 恰等于 4 章的 Barbier 常数 $\pi/2$。垂直投针给出 $\hat\pi=2$，近平行时估计发散，故最直觉的角度反而最差。

**注（瞄准改变什么，不改变什么）**. 旋转观察者视角不改变任何结果，因为问题只依赖相对角 $\theta$。固定瞄准方向但让针自由翻滚、或瞄准均匀但针始终锁定飞行方向，也都不改变结果，因为这两种情况下 $\theta$ 的边缘分布都是均匀的。这正是定理 3.19 的不可辨识性：估计量只看到边缘分布的偶次余弦部分，看不到该分布是如何生成的。径向指向投掷者只有在落点绕观察者旋转对称时才无偏；若投掷者在一侧且距离很远，角度集中在单一方向附近，估计值发散（仿真值 $203.97$，脚本 `fixed_orientation.py`）。真正起作用的是方向集中度，而非视角。

**注（同一机制，相反方向）**. 命题 3.22 与 4.3 节的固定方向偏差是同一个恒等式的两面。扔飞镖时朝向分布提供 $\mu_f=|\sin\alpha|$，估计量把各向同性常数 $\mu_u=2/\pi$ 取倒数，故偏差为 $\mu_u/\mu_f-1$；固定方向切片时标本提供 $\mu_{\rm eff}=\mathrm{TV}_y/L$，估计量乘以 $1/\mu_u$，故偏差为 $\mu_{\rm eff}/\mu_u-1=(\pi/2)\,\mathrm{TV}_y/L-1$。两个比值互为倒数，因为前者解的是 $\pi=2/\mu_u$，后者解的是长度。二者为零当且仅当有效泛函等于 $2/\pi$。

一句话：**单一锁死方向可以做到无偏，但只在 $\alpha^*=\arcsin(2/\pi)$ 处；瞄准的随机性只通过它所生成的边缘角度分布起作用。**

---

## 3.10  本章小结

本章把"布丰投针"从一个计算 $\pi$ 的古董游戏，重新定位为**一个可严格优化的蒙特卡洛实验**，主要产出：

- 用 delta 方法给出两类估计量的**精确方差**（引理 3.1、3.2），其中经典法方差对**任意** $r$（含多交点）成立；
- 证明**支配定理 3.3**：角度平均估计量的方差恒不超过任何压线计数估计量，长针只渐近逼近、绝不反超——纠正了"长针更优"的直觉；
- 证明**对偶采样无效**（引理 3.4）并以机器精度验证；
- 给出**控制变量的循环性刻画**（引理 3.5 + 定理 3.6）：oracle 降方差 $41\%$ 但依赖已知 $2/\pi$，pilot 自估则净亏损 $\sqrt2$ 倍；
- 证明分层采样有**闭式** $N\sin(\pi/N)$、误差 $-\pi^3/6N^2$，并指出其即阿基米德割圆术——揭示"最优随机实验→确定性几何"的对偶；
- 给出交点数的**完整分布**（引理 3.7 + 推论 3.8），并证明**过分散相变定理 3.9**（临界 $r_*\approx6.440$，大 $r$ 强过分散，Poisson 近似仅在一点成立）；
- 证明**有效估计定理 3.11**：角度平均估计量是稳健无偏类中唯一的最小方差无偏估计，恰好达到 Cramér–Rao 下界，是"角度估 $\pi$"类问题的**绝对最优**；
- **正交网格完整解**（3.8 节）：网格恒等式与双重支配（定理 3.13），地板降至 $0.0943/N$——**方差 24.5 倍**的改善且与 3.11 相容；
- **设计原理**（命题 3.15–3.16）：偏移网格族闭式 $\hat\pi(\delta)=N\sin(\pi/N)/\cos(\pi(2\delta-1)/N)$——阿基米德中点**并非最优**：$\delta_\pm$ 是类内唯一 $O(N^{-4})$ 设计（命题 3.16 给出唯一性与符号分区，图 3.3 汇总全部结果）；
- **各向异性投放**（3.9 节）：方向偏倚使两类估计量**同时**产生相同系统偏差 $2/\mu_f$（定理 3.17），偏差只由偶次余弦谐波驱动、奇次谐波与正弦项不可辨识（引理 3.18、定理 3.19）；用角度样本矩构造的修正估计量把偏差压低 2–3 个数量级（定理 3.20，表 3.8–3.9），正交网格对一阶各向异性**精确免疫**（命题 3.21）；
- 锁死朝向的极端情形（3.9.1 节）：飞镖式固定角 $\alpha$ 投放给出 $\hat\pi\to2/|\sin\alpha|$，对所有 $r$ 成立，且有**唯一无偏角** $\alpha^*=\arcsin(2/\pi)\approx39.54^\circ$（命题 3.22、表 3.10），垂直投放最差、低估 $36\%$；瞄准或自转随机化可恢复无偏，因为只有边缘角度分布起作用；同一倒数偏差比揭示了它与固定方向立体学切片的对偶关系；
- 全部理论均由重跑一致的 Python 脚本数值验证（表 3.1–3.9 与 `verify_final.py`、`grid_and_design.py`、`anisotropy_bias.py`、`anisotropy_grid.py`）。

这些是对 Buffon/Barbier 经典框架的**系统性实验设计与精细方差分析**，属"小而深、严谨完整"类型，与第 2 章理论、第 4 章应用共同构成"理论—优化—应用"闭环。

---

# 第 4 章  现实应用：立体学与居家验证

## 4.1 立体学公式

布丰投针在现实中最直接的应用是**立体学（stereology）**：给定一个二维切片图像，用一组等间距平行线叠加其上，数曲线与线的交点总数 $I$，即可估计曲线的总长度。

经典公式（Smith & Guttman, 1953；Cruz-Orive, 1997）：

$$L_{\text{total}} = \frac{\pi}{2}\,d\,I,$$

其中 $d$ 是线间距，$I$ 是该线族与待测曲线的**交点总数**（若用单位线长交点密度 $I_L=I\cdot d/A$（$A$ 为图像面积），则密度形式为 $B_A=\tfrac\pi2 I_L$，见 4.4 节）。

推导正是面条定理的"对偶"用法：固定曲线、随机化线族，长度 $L$ 的曲线与间距 $d$ 的各向同性随机平行线族的期望交点数为 $\mathbb E[I]=\tfrac{2L}{\pi d}$，反解即得 $L=\tfrac\pi2\,d\,\mathbb E[I]$；以一次实验的实测交点数代替期望便是估计公式。**注意公式要求各向同性**：待测曲线相对线族方向均匀（或把线族旋转多次取平均）。对强各向异性的样本，固定方向会产生系统偏差——4.3 节的数字化实验将定量演示这一点（偏差可达 $+26\%$）。这一"非各向同性 $\Rightarrow$ 系统偏差"现象的理论根源——偏差公式、不可辨识性与修正估计量——正是 3.9 节的定理 3.17–3.20（线族方向分布非均匀即该处 $\theta\sim f$ 设定的对偶）。三维版本（平面探针）见 4.5 节。

## 4.2 居家验证实验

### 实验 1：意大利面法

材料：煮熟的意大利面一把、硬纸板、尺、笔。

步骤：
1. 在纸板上画一组间距 $d=1\text{ cm}$ 的平行线；
2. 将煮熟的意面随机平铺在板上，记录总根数与摆放方向；
3. 数所有面条与平行线的交点数 $I$；
4. 用公式 $L_{\text{est}} = \frac{\pi}{2}\,d\,I$ 估计总长度；
5. 取出面条拉直，用尺测量实际总长度 $L_{\text{true}}$；
6. 计算相对误差 $\frac{|L_{\text{est}}-L_{\text{true}}|}{L_{\text{true}}}$。

预期：当面条根数较多（$N\ge 50$）、铺展充分随机时，估计误差通常 $<10\%$。

### 实验 2：树叶叶脉法

材料：一片完整叶子、打印机、数码相机、图像处理软件（如 ImageJ）。

步骤：
1. 打印一组间距 $d$ 的平行线透明胶片；
2. 将胶片叠在叶子的扫描/照片上；
3. 数叶脉与平行线的交点数 $I$；
4. 用公式 $L_{\text{est}} = \frac{\pi}{2}\,d\,I$ 估计叶脉总长；
5. 用 ImageJ 的"Analyze Particles"（自动粒子分析）或手动 tracing 测得真值；
6. 对比误差。

### 实验 3：手绘曲线法

用钢笔在白纸上随机画一条连续曲线，拍照后用相同方法叠加网格线计数。可研究不同"曲折程度"的曲线（平滑曲线 vs 分形风格曲线）的估计效果。

## 4.3 数字化验证实验：无偏性、各向同性条件与误差标度

实体实验（4.2 节）的精度受手工铺放随机性限制，难以系统地扫参数。作为其可控基线，本节在数值环境中实现同一实验（脚本 `stereology_demo.py`，随机种子固定、可一键复现）：把曲线离散为足够细的折线（真长由解析式或折线长度精确给出），叠加随机方向、随机偏移的平行线族；交点数按线段投影**精确计数**（无离散化误差），以 $L_{\text{est}}=\tfrac\pi2\,d\,I$ 估计。共五个数字标本：圆（各向同性）、正弦波 $y=0.8\sin 3x$、随机 Fourier 曲线、Koch 分形曲线（5 次迭代，真长 $3\cdot(4/3)^5$ 精确已知）、叶脉网络（主脉 + 12 条侧脉）。

### 4.3.1 各向同性条件的定量验证

### 表 4.1  固定水平方向 vs 8 方向平均（$d=L/20$，60 次独立实现的相对误差 %）

| 标本 | 真长 $L$ | 固定方向偏差（理论） | 固定方向偏差（经验） | 8 方向平均（经验） |
|---|---|---|---|---|
| 圆 | 6.283 | $+0.0\%$ | $+0.0\pm7.6\%$ | $+0.4\pm2.7\%$ |
| 正弦波 | 7.448 | $+25.9\%$ | $+25.7\pm12.3\%$ | $+0.6\pm7.1\%$ |
| 随机曲线 | 6.336 | $+12.6\%$ | $+13.9\pm11.9\%$ | $+0.5\pm5.4\%$ |
| Koch 曲线 | 12.642 | $-9.4\%$ | $-15.2\pm97.3\%$ | $-2.3\pm16.0\%$ |
| 叶脉网络 | 17.046 | $-27.6\%$ | $-27.2\pm17.1\%$ | $+0.2\pm6.7\%$ |

固定方向的系统偏差有精确理论：固定方向时 $\mathbb E[I]=\mathrm{TV}_y/d$，其中 $\mathrm{TV}_y$ 为曲线竖直方向的总变差 $\sum|\mathrm{d}y|$，故相对偏差 $=(\pi/2)\,\mathrm{TV}_y/L-1$——表中"理论"列与之吻合（正弦波 $+25.9\%$ 对 $+25.7\%$，叶脉 $-27.6\%$ 对 $-27.2\%$）。圆本身各向同性，固定方向亦无偏。8 个随机方向取平均后，所有标本的偏差都回到 $0$ 附近，验证公式在各向同性意义下无偏。Koch 曲线的固定方向误差分布极端重尾（$\pm97\%$），因其交点数对方向高度敏感——这正是立体学实践中"多方向切片"准则的出处。它与命题 3.22 的锁死朝向扔飞镖是同一偏差机制的对偶读法：那里估计量对各项同性常数取倒数，偏差为 $\mu_u/\mu_f-1$；这里估计量乘以该常数，偏差为 $\mu_{\rm eff}/\mu_u-1$。

![图 4.1 数字化平行线长度估计](plot_stereology.png)

图 4.1：四个标本各叠加一次随机网格，红点为计数的交点；图题给出 $\hat L$ 与真长的对比。

### 4.3.2 误差标度

### 表 4.2  正弦波标本，16 方向平均，$d$ 变化（60 次实现）

| $d$ | $\mathbb E[I]=2L/(\pi d)$ | 误差均值 % | 误差 sd % |
|---|---|---|---|
| $L/10$ | 6.4 | $+0.61$ | 6.44 |
| $L/20$ | 12.7 | $-0.75$ | 4.84 |
| $L/40$ | 25.5 | $-0.21$ | 4.69 |
| $L/80$ | 50.9 | $+0.03$ | 4.30 |

误差均值在所有 $d$ 下都在 $0$ 附近（无偏）；误差 sd 随 $d$ 减小先降、后趋于约 $4\%$ 的平台。原因很直观：交点计数噪声随 $\mathbb E[I]\propto1/d$ 增大而消失，剩余方差由**方向采样**主导——固定方向数 $J$ 时，方向平均的残余波动与 $d$ 无关。

### 表 4.3  正弦波标本，$d=L/40$，方向数 $J$ 变化（200 次实现）

| $J$ | 误差均值 % | 误差 sd % | $J\cdot\mathrm{sd}^2$ |
|---|---|---|---|
| 1 | $+1.67$ | 18.13 | 329 |
| 2 | $+1.16$ | 12.97 | 336 |
| 4 | $+0.04$ | 9.37 | 352 |
| 8 | $-0.38$ | 6.44 | 332 |
| 16 | $-0.13$ | 3.98 | 253 |
| 32 | $+0.00$ | 3.38 | 365 |

$J\cdot\mathrm{sd}^2$ 在 $\pm15\%$ 内近似常数，即 $\mathrm{sd}\propto1/\sqrt J$。因此提高精度的正确途径是**增加独立方向数（或实现数）**，而非无限减小 $d$——与立体学实践中"多方向、多切片"的设计准则一致。

### 4.3.3 对实体实验的精度预期

上述标度律可直接换算到 4.2 节的居家实验。以意面实验为例：$d=1\,\mathrm{cm}$、50 根长约 6 cm 的面条总长约 $L=300\,\mathrm{cm}$，期望交点数 $\mathbb E[I]=2L/(\pi d)\approx190$，计数噪声给出的单次相对误差约 $1/\sqrt{190}\approx7\%$——与 4.2 节"误差 $<10\%$"的预期一致。叶脉等方向性强的标本则必须旋转线族（或多张切片）取平均，否则会带上表 4.1 所示的系统性偏差。

## 4.4 三维推广：Cauchy–Crofton 曲面公式

二维的 $B_A=\tfrac\pi2\,I_L$ 只是布丰思想在测量学中的起点。它的**三维版**才是立体学真正的主战场，且同样是"随机探针 + 计数交点"的唯一后果。

**命题 4.1（Cauchy–Crofton 曲面公式）.** 设 $\Sigma\subset\mathbb R^3$ 是面积为 $S$ 的可求长曲面，随机直线 $L$ 与 $\Sigma$ 的交点数记为 $w(L)$，直线测度取标准不变形式 $\mathrm{d}L=\mathrm{d}p\,\mathrm{d}\omega$（$p$ 为垂足偏移、$\mathrm{d}\omega$ 为方向对全单位球面 $S^2$ 的立体角元），则

$$S=\frac{1}{2\pi}\int w(L)\,\mathrm{d}L.$$

*证明思路.* 对 $\Sigma$ 的面元 $\mathrm{d}A$（法向 $\nu$），能与它相交的直线测度为 $\int_{S^2}|\cos\theta|\,\mathrm{d}\omega\,\mathrm{d}A=2\pi\,\mathrm{d}A$（$\theta$ 为直线方向与 $\nu$ 的夹角，$\int_{S^2}|\cos\theta|\mathrm{d}\omega=2\pi$）；对面积分即得。（部分文献取方向为半球面元或对交点数减半计数，常数相应写为 $1/\pi$。）$\square$

检验：半径 $R$ 的球面，$w=2$（每条穿过球体的直线出入各一次），$\int w\,\mathrm{d}L=4\pi\int_0^R2\cdot2\pi b\,\mathrm{d}b=8\pi^2R^2$，除以 $2\pi$ 恰为 $4\pi R^2$。$\checkmark$

**命题 4.2（Smith–Guttman 三维对偶）.** 在立体学记号下，单位体积内任一结构（血管网络、细胞膜、孔隙界面）的**表面积密度** $S_V$ 可依次用线探针或面探针无偏估计：

$$S_V=2\,I_L,\qquad S_V=\frac{4}{\pi}\,B_A,$$

其中 $I_L$ 是单位长度随机线与该曲面族的交点数，$B_A$ 是单位面积随机制面上该曲面族截出的曲线长度密度。

**与本文的关系.** 命题 4.2 的证明结构与第 2 章完全相同——先用期望线性性对"单个面元"算其被随机线穿过的概率，再对面积分。也就是说，**布丰投针的期望线性性论证，经过两次维度提升，直接长成了现代立体学/医学影像度量的基石**。真实场景里，CT/MRI 的三维重建、材料孔隙率的无损检测、肿瘤血管密度的病理评估，用的都是这两个公式。

**顺带可做的方向.** 与二维的"最优实验设计"完全平行地，曲面探针的采样方差、分层/拟蒙特卡洛（低差异序列）加速仍留给未来工作；而**空间曲线**（毛细血管）的三维对应已在下一节完成。

## 4.5 三维布丰投针：平面探针、毛细血管长度与「π 的消失」

4.1–4.3 的长度公式 $L=(\pi/2)dI$ 是二维的：先把三维标本切成薄片，再在切片上用线族数交点。但毛细血管本身是**空间曲线**——共聚焦、光片显微与 micro-CT 给出的已经是三维图像，先切片既浪费信息，又引入 4.3 节量化的方向偏差。于是问题自然变成：**在三维里直接"投针"，公式是什么？构型又该取哪一种？**

**构型的选择.** 二维里"针 vs 平行线"是唯一自然的选择；三维里针可以与**平行平面族**（余维 1）、**平行直线族**（余维 2）或**点阵**相交。测长度要用余维 1 的探针（平面）——这正是医学三维成像的天然切片方向；测曲面面积才用直线（命题 4.1 的 Cauchy–Crofton）。下面只做前者。

![图 4.2 三维平面探针的两种构型](plot_3d_probe.png)

图 4.2：(a) 单根线段与间距 $d$ 的平行平面族——交点数期望为 $L/(2d)$，判据是半投影 $\frac L2|\cos\theta|$；(b) 空间曲线（毛细血管）穿过同一族平面——直接数交点 $I$，用 $\hat L=2d\,I$ 估长，无需切片。

**定理 4.3（三维布丰公式）.** 设长度为 $L$ 的线段在 $\mathbb R^3$ 中取向各向同性均匀，与间距为 $d$ 的平行平面族独立投掷，交点数 $X$ 满足
$$\mathbb E[X]=\frac{L}{2d}\quad(\text{任意 }L),\qquad P(X\ge1)=\frac{L}{2d}\quad(L\le d).$$
*证明.* 设平面法向 $\mathbf n$、线段方向 $\mathbf u$（$|\mathbf u|=1$），针心到最近平面的距离 $Y\sim U[0,d/2]$。给定 $\mathbf u$ 时，线段与平面的交点数期望为 $\frac{L}{d}|\mathbf u\cdot\mathbf n|$（把线段投影到法向、除以间距）。对各向同性 $\mathbf u$ 用 LOTUS 取期望，
$$\mathbb E|\mathbf u\cdot\mathbf n|=\frac{1}{4\pi}\int_{S^2}|\cos\theta|\,\mathrm d\Omega=\frac12,$$
其中 $\theta$ 为 $\mathbf u$ 与 $\mathbf n$ 的夹角。代入即得。$\blacksquare$

请注意：这里**没有 π**。二维的同类推导要算 $\mathbb E|\sin\theta|=2/\pi$，π 来自圆周上的平均；到了球面，$\mathbb E|\cos\theta|$ 恰好是 $1/2$。

**推论 4.4（无 π 的长度估计量）.** $\hat L=2d\,\bar X$ 是 $L$ 的无偏估计；当 $L\le d$ 时 $X$ 服从两点分布，故
$$\mathrm{Var}(\hat L)=\frac{4d^{2}}{N}\cdot\frac{L}{2d}\Big(1-\frac{L}{2d}\Big),\qquad \frac{\mathrm{sd}(\hat L)}{L}=\frac{1}{\sqrt N}\sqrt{\frac{2d}{L}-1}.$$
（$L=d$ 时恰为 $1/\sqrt N$。注意估计对象是**长度**，不是 π。）$\blacksquare$

**命题 4.5（维数阶梯：π 到底去哪了）.** 在 $n$ 维空间中，长度 $L$ 的线段与间距 $d$ 的超平面族相交，$\mathbb E[X]=(L/d)\,c_n$，其中
$$c_n=\mathbb E_{S^{n-1}}|\cos\theta|=\frac{\Gamma(n/2)}{\sqrt\pi\,\Gamma\big((n+1)/2\big)}.$$
于是 $c_2=2/\pi\approx0.6366$（π 出现）、$c_3=1/2$、$c_4=4/(3\pi)\approx0.4244$、$c_5=3/8$。**π 不是布丰问题的固有常数，而是二维探针几何的痕迹**：偶数维的 $c_n$ 含 π，奇数维的 $c_n$ 为有理数——三维恰好是「π 消失」的最低维。这也解释了为什么立体学的二维长度公式带 $\pi/2$，三维平面探针公式只带 $2$。

**定理 4.6（三维各向异性的偏差与修正）.** 若线段取向服从一般分布 $f$（不再球面均匀），记 $\mu_f=\mathbb E_f|\cos\theta|$、$\langle P_{2k}\rangle=\mathbb E_f[P_{2k}(\cos\theta)]$（$P_{2k}$ 为 Legendre 多项式），则
$$\mu_f=\frac12+\frac58\langle P_2\rangle-\frac{3}{16}\langle P_4\rangle+\frac{13}{128}\langle P_6\rangle-\cdots,$$
朴素估计量 $\hat L=2d\bar X$ 的相对偏差为 $2\mu_f-1=\frac54\langle P_2\rangle-\frac38\langle P_4\rangle+\cdots$。**只有偶次 Legendre 矩可见**——这正是 3.9 节「只有偶次余弦谐波」的三维对应，不可辨识性照搬：奇次各向异性在平面计数中完全隐形。
修正估计量（$\langle\hat P_{2k}\rangle$ 为三维成像中可提取的血管切向量样本矩）：
$$\hat L_{\rm corr}=\frac{d\,\bar X}{\frac12+\frac58\langle\hat P_2\rangle-\frac{3}{16}\langle\hat P_4\rangle}.$$

### 表 4.4 三维平面探针的三项验证（脚本 `buffon3d.py`，种子 20261029）

| 检验 | 设定 | 理论 | 模拟 |
|---|---|---|---|
| (a) 三维布丰公式 | $L/d=0.25,\ 0.5,\ 1,\ 2,\ 4$ | $L/(2d)$ | 偏差 $-0.9\%\sim+0.3\%$ |
| (b) 各向异性 $\varepsilon=0.2$ | $f\propto1+\varepsilon P_2$ | 偏差 $+5.05\%$ | $+5.32\%$；修正后 $+0.26\%$ |
| (b) 各向异性 $\varepsilon=0.4$ | 同上 | $+9.99\%$ | $+10.06\%$；修正后 $+0.06\%$ |
| (b) 各向异性 $\varepsilon=-0.3$ | 同上 | $-7.58\%$ | $-7.43\%$；修正后 $+0.16\%$ |
| (c) 空间曲线（毛细血管模型） | 真长 $L=28.648$，$d=0.25$ | $\mathbb E[I]=L/(2d)=57.3$ | 12 次随机取向 $\bar I=58.25$，$\hat L=29.13$（$+1.67\%$） |

**注（为什么医学上仍常用二维切片）.** 定理 4.6 说明：三维平面探针本身无偏，但它对**样本取向**敏感——肌肉、心肌中的毛细血管沿肌纤维排列，$\langle P_2\rangle\neq0$，切片方向选得不好，二维公式的偏差可达 4.3 节 $+26\%$ 的量级。三维成像的价值不只是"不用切片"，更在于让切向量可测、使定理 4.6 的修正项可算；这也是把 3.9 节的「偏差—不可辨识—修正」三步曲完整搬到三维的意义。

一句话：**二维里 π 是常数，三维里 π 是痕迹；跟着维数走的不变对象，是「计数 × 间距 = 长度」这一条。**

---

# 第 5 章  结论与展望

## 5.1 主要结论

本文的创新点已在 1.4 节逐项对照给出，概括为一句话：把布丰投针从"估计 $\pi$ 的古董游戏"重建为**可严格优化的统计实验**，并给出"相对最优—分布相变—绝对最优"的三层刻画。按章节归纳的主要结论如下：

1. 用期望线性性统一重证了 Buffon 交点公式与 Barbier 面条定理（并由此推出 Barbier 定宽曲线周长定理）；
2. 对两类蒙特卡洛估计量给出对任意针长比 $r$ 成立的精确方差公式，并证明**支配定理**：角度平均法一致最优，长针只能逼近、绝不反超；
3. 在分布层面证明交点数的**过分散相变**（临界 $r_*\approx6.44$，Poisson 近似仅在一点成立）与角度平均估计量的 **Cramér–Rao 绝对最优性**；
4. 角度可设计时，最优实验闭式坍缩为 $N\sin(\pi/N)$——恰是阿基米德割圆术；控制变量在该模型中"oracle 循环、pilot 必亏"，对偶采样严格有害；
5. 将交点计数迁移到立体学长度公式 $L=\tfrac\pi2 dI$，以五个数字标本定量验证其无偏性、各向同性条件（固定方向偏差可达 $+26\%$）与 $\mathrm{sd}\propto1/\sqrt J$ 的误差标度，并给出居家可执行的验证方案；
6. 完整解决正交网格情形：网格恒等式与双重支配使方差地板降至 $0.0943/N$（比单线低 24.5 倍）；偏移族闭式表明阿基米德中点网格并非设计最优，存在 $O(N^{-4})$ 的高斯偏移 $\delta_\pm$；
7. 堵上全篇隐含的均匀投放假设（3.9 节）：方向偏倚使两类估计量**同时**产生相同系统偏差 $2/\mu_f$（定理 3.17），偏差只由投放密度的偶次余弦谐波驱动、奇次谐波与正弦项不可辨识（引理 3.18、定理 3.19）；基于角度样本矩的修正估计量将偏差压低 2–3 个数量级（定理 3.20），且正交网格对一阶各向异性**精确免疫**（命题 3.21）——网格的优势从方差延伸到稳健性；
8. 把长度公式升到三维（4.5 节）：线段与平行平面族的期望交点数**恰为 $L/(2d)$**，π 在此消失；维数阶梯 $c_n=\Gamma(n/2)/(\sqrt\pi\,\Gamma((n+1)/2))$ 说明 π 只是二维探针几何的痕迹（奇数维为有理数）。三维各向异性只经**偶次 Legendre 矩**造成偏差（定理 4.6），用切向量样本矩可把 $5$–$10\%$ 的偏差压回 $0.3\%$ 以内，空间曲线（毛细血管模型）的数值实验给出 $+1.67\%$ 的估计误差（表 4.4）。
9. 解决各向异性投放的锁死朝向极端（3.9.1 节）：飞镖式固定角 $\alpha$ 给出 $\hat\pi\to2/|\sin\alpha|$（与 $r$ 无关），有**唯一无偏角** $\alpha^*=\arcsin(2/\pi)\approx39.5402^\circ$（命题 3.22、表 3.10），垂直投放低估 $36\%$；旋转视角或随机化瞄准/自转不改变边缘角度分布、因而恢复无偏，同一倒数偏差比表明固定方向立体学切片是其对偶问题（4.3 节）。

## 5.2 局限与未来工作

- 本文主要研究平行线与正交网格（3.8 节已完整处理后者）；**一般晶格**（三角格、矩形非等距网格、随机取向叠加）的方差地板与设计最优性仍开放；
- 数字化实验验证了公式的统计性质；实体部分仍为居家小规模验证，未来可尝试**显微镜图像**（如植物表皮细胞壁、血管切片）做真正的立体学应用；"投掷装置导致的角度分布不均匀"对估计量的影响已在 3.9 节定量处理（偏差公式、不可辨识性与修正估计量），其对**一般**取向密度的完整可辨识性刻画留待后续；
- 方差缩减方法（分层、对偶、控制变量）在曲线长度估计中的通用性可进一步推广；
- 第 4.4 节的三维 Cauchy–Crofton 曲面公式与 4.5 节的平面探针长度公式，可按本文"最优实验设计"的手法继续研究其探针采样方差与**拟蒙特卡洛（低差异序列）加速**；三维各向异性的完整可辨识性（高次 Legendre 矩、非轴对称分布）亦待展开；
- 3.9.1 节的锁死朝向核 $1/|\sin\alpha|$ 同时支配斜程辐射传输：Capture101 分层斜程晚霞模型中，光线斜穿水平云层的放大倍数恰为 $m=1/\sin\alpha_{\rm eff}$，而布丰唯一无偏角 $\alpha^*=\arcsin(2/\pi)$ 正好使 $m=\pi/2$，即 4 章的 Barbier 常数。这是两个独立测量问题之间的结构类比，作为跨领域回响记录，并非共享定理；
- 第 3.7 节的过分散相变指示一个可能的统计反问题：已知交点数样本时反推隐藏线距 $d$ 与线场方向（其可辨识性分析留待后续）。

---

## 5.3 给实践者的建议

- **能记角度就用角度平均估计量。** 不必判断压线，方差 $1.519^2/N$ 与针长无关，且在方差上支配一切计数法（3.3 节）。
- **用实体装置就别随机投，直接设计角度。** 等分网格给出阿基米德式 $N\sin(\pi/N)$；高斯偏移 $\delta_\pm$ 达 $O(N^{-4})$（3.8 节）。
- **切片测量至少平均 8 个独立方向。** 固定方向对叶脉型标本的系统偏差可达约 $27\%$；多方向平均可消偏，误差按 $1/\sqrt J$ 下降（4.3 节）。
- **记录取向分布。** 有了样本矩，3.9 节（二维）或 4.5 节（三维）的各向异性修正几乎零成本，能消掉一个会被误认成噪声的系统偏差。
- **三维成像直接数平面交点。** $\hat L=2d\bar X$ 既不需要切片也不含 π；血管有取向时，用 4.5 节的 Legendre 矩修正。

## 参考文献

**经典文献**
- Buffon, G.-L. L. (1777). *Essai d'arithmétique morale*. Paris.
- Laplace, P. S. (1812). *Théorie analytique des probabilités*. Paris.
- Barbier, E. (1860). Note sur le problème de l'aiguille et le jeu du joint couvert. *Journal de Mathématiques Pures et Appliquées*, 2e série, 5, 273–286.

**立体学**
- Delesse, A. (1848). Procédé mécanique pour déterminer la composition des roches. *Annales des Mines*, série 4, 13, 379–388.
- Smith, C. S., & Guttman, L. (1953). Measurement of internal boundaries in three-dimensional structures by random sectioning. *Journal of Metals*, 5(1), 81–87（同时刊于 *Trans. AIME*, 197, 81–87）.
- Cruz-Orive, L. M. (1997). Stereology of single objects. *Journal of Microscopy*, 186(2), 93–107.

**蒙特卡洛、方法论与 Lazzarini 争议**
- Metropolis, N., & Ulam, S. (1949). The Monte Carlo method. *Journal of the American Statistical Association*, 44(247), 335–341.
- Hammersley, J. M., & Handscomb, D. C. (1964). *Monte Carlo Methods*. Methuen.
- Gridgeman, N. T. (1960). Geometric probability and the number $\pi$. *Scripta Mathematica*, 25, 183–195.（汇总 Wolf (1850)、Smith (1855)、Fox (1884)、Lazzarini (1901) 的历史投针数据）
- Badger, L. (1994). Lazzarini's lucky approximation of $\pi$. *Mathematics Magazine*, 67(2), 83–91.

**现代立体学、设计理论与仿真**
- Baddeley, A., & Vedel Jensen, E. B. (2005). *Stereology for Statisticians*. Chapman & Hall/CRC.
- Baddeley, A., Rubak, E., & Turner, R. (2015). *Spatial Point Patterns: Methodology and Applications with R*. CRC Press.
- Brown, D. L. (2017). Practical stereology applications for the pathologist. *Veterinary Pathology*, 54(3), 358–368.
- Dick, J., Kuo, F. Y., & Sloan, I. H. (2013). High-dimensional integration: the quasi-Monte Carlo way. *Acta Numerica*, 22, 133–288.
- Giles, M. B. (2015). Multilevel Monte Carlo methods. *Acta Numerica*, 24, 259–328.
- Kiefer, J. (1959). Optimum experimental designs. *Journal of the Royal Statistical Society: Series B*, 21(2), 272–304.
- Kroese, D. P., Taimre, T., & Botev, Z. I. (2011). *Handbook of Monte Carlo Methods*. Wiley.
- Mouton, P. R. (2011). *Unbiased Stereology: A Concise Guide*. Johns Hopkins University Press.
- Niederreiter, H. (1992). *Random Number Generation and Quasi-Monte Carlo Methods*. SIAM.
- Owen, A. B. (2013). *Monte Carlo Theory, Methods and Examples*. Stanford University（在线书）.
- Pukelsheim, F. (2006). *Optimal Design of Experiments*. SIAM.
- Schmitz, C., & Hof, P. R. (2005). Design-based stereology in neuroscience. *Neuroscience*, 130(4), 813–831.
- West, M. J. (2012). *Basic Stereology for Biologists and Neuroscientists*. Cold Spring Harbor Laboratory Press.

**附录 A：Python 模拟代码**

六个脚本均可一键复现（随机种子固定）：
- `buffon_optimal_experiment.py`：clean / classic / pilot 控制变量 / 对偶 / 分层五种估计量，生成表 3.1–3.5 与图 3.1、3.2；
- `verify_final.py`：审计脚本——短针闭式校验、$R(r)$ 数值行为、相变阈值 $r_*$ 扫描、闭式 PMF 对照蒙特卡洛、Cramér–Rao 数值与偏差量级；
- `stereology_demo.py`：第 4.3 节数字化平行线长度估计实验，生成表 4.1–4.3 与图 4.1；
- `grid_and_design.py`：3.8 节审计——正交网格恒等式、网格 vs 单线对比（表 3.6）、偏移族闭式与 $\delta_\pm$ 的 $O(N^{-4})$（表 3.7）。
- `fixed_orientation.py`：3.9.1 节审计——锁死朝向偏差 $2/|\sin\alpha|$、无偏角 $\alpha^*=\arcsin(2/\pi)$、随机化变体与立体学对偶（表 3.10）；
- `make_paper_figures.py`：图 3.4–3.7 的闭式公式绘图（相变、偏移族、各向异性谐波、锁死朝向曲线）。

运行命令：

```bash
python buffon_optimal_experiment.py
python verify_final.py
python stereology_demo.py
python grid_and_design.py
python fixed_orientation.py
python make_paper_figures.py
```

**关于问题缘起的说明（非文献引用）**

3.4.2 节最初的猜想来自日常观察而非文献：沿圆心切开的披萨给出一束过心直径，而一段讲古人"割圆术"逼近 $\pi$ 的短视频让人想到，若把这束直径当作按规律角度投下的布丰投针，会不会出现特殊常数。这一条个人思路记于 1.1 节，不列入参考文献；割圆术的数学源流为阿基米德与祖冲之，投针问题、立体学与最优设计的正式文献均已在上文逐一引用。

