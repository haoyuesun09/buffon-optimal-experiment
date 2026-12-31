# 布丰投针的最优实验设计

**期望线性性、支配定理与立体学应用**

孙昊跃（Jude）· 北京市第一〇一中学 · 2026

[English README](README.md)

> 以公开仓库形式发布的中英文论文与可复现代码。不投稿期刊、不申请 DOI，引用请以仓库地址与版本号为准。

---

## 这个问题的来路

起点是一张披萨。

把披萨沿圆心切开，得到一束交于同一点的直径。那阵子我还看了一段短视频，讲的是古人"割圆术"：在内接三角形、内接多边形上用三角函数逼近圆周率 $\pi$（阿基米德的多边形法，在中国由祖冲之推到极高精度）。

两个画面撞在一起，我冒出一个很朴素的念头：**如果把这束披萨直径看作布丰投针，不随机投，而是按规律分布的角度投，会不会冒出新的特殊常数，或者藏在角度里的巧合？**

这个餐桌上的小猜想，恰好长成了整篇论文：

- 规律角度正是 3.4.2 节的分层设计，闭式 $\hat\pi_{\text{strat}} = N\sin(\pi/N)$ *就是*阿基米德割圆术：披萨与割圆术，原来是同一个实验被看了两遍。
- 再往前推一步（3.8 节），显而易见的等分网格**并非最优**；高斯偏移 $\delta_\pm = (1\pm1/\sqrt3)/2$ 让 $N^{-2}$ 首项精确对消，误差达 $O(N^{-4})$。特殊值确实存在，只是不是当初预期的那个。
- 继续追问"为什么概率公式里会有 $\pi$"，带来了更深的一次转向：核心不是估 $\pi$，而是**用交点计数量曲线长度**，直通立体学（病理切片上数毛细血管交点估总长）。

完整的缘起写进了论文摘要与 1.1 节，并在参考文献末尾以"非文献引用"的作者注记记录。

## 主要结果

1. **一把钥匙**：期望的线性性，几行证出 Buffon 交点公式 $P=2L/(\pi d)$ 与 Barbier 面条定理。
2. **支配定理**：对任意针长比 $r=L/d$（含 $L>d$），角度平均估计量方差恒不大于任何压线计数估计量；长针只能渐近逼近，不能反超。
3. **分布与相变**：交点数有闭式 PMF，方差均值比在唯一临界值 $r_*\approx6.4403$ 处穿越 1，Poisson 近似仅在一点成立。
4. **绝对最优**：角度平均是稳健无偏类里的唯一 UMVU，达到 Cramér–Rao 下界；对偶采样严格有害，控制变量呈"oracle 有增益、pilot 必亏 $\sqrt2$"的循环。
5. **最优设计**：分层角度给出 $N\sin(\pi/N)$；正交网格把方差地板降 24.5 倍（$2.3065/N\to0.0943/N$）；高斯偏移 $\delta_\pm$ 达 $O(N^{-4})$。
6. **稳健性**：各向异性投放使两类估计量同乘偏差 $2/\mu_f$，仅由偶次余弦谐波驱动；样本矩修正可压低 2–3 个数量级；正交网格对一阶各向异性精确免疫；锁定朝向 $\hat\pi\to2/|\sin\alpha|$，唯一无偏角 $\alpha^*=\arcsin(2/\pi)\approx39.5402^\circ$。
7. **应用与维度**：立体学公式 $L=(\pi/2)dI$ 经五个数字标本验证；三维下线段对平行平面族的期望交点数恰为 $L/(2d)$，**$\pi$ 消失**，维数阶梯 $c_n=\Gamma(n/2)/(\sqrt\pi\,\Gamma((n+1)/2))$ 说明 $\pi$ 只是二维探针几何的痕迹。

## 目录

| 路径 | 内容 |
|---|---|
| `paper/Paper_Buffon_Optimal_Design_ZH.pdf` | 中文主稿 |
| `paper/Paper_Buffon_Optimal_Experiment_English.pdf` | 英文主稿 |
| `paper/Paper_Buffon_Optimal_Experiment_English_TOC.pdf` | 英文带目录版 |
| `paper/Paper_Buffon_Optimal_Experiment_English_Senior_Thesis_Style.pdf` | 高中论文版式英文版 |
| `paper/*.docx` | 可编辑 Word 版（中 / 英） |
| `src/paper_Draft_full.md`、`src/paper_Draft_en.md` | Markdown 源稿 |
| `figures/` | 全部 11 张图（含中英框架图两版） |
| `code/` | 六个固定种子复现脚本 |

## 一键复现

```bash
pip install -r code/requirements.txt
python code/buffon_optimal_experiment.py
python code/verify_final.py
python code/stereology_demo.py
python code/grid_and_design.py
python code/fixed_orientation.py
python code/make_paper_figures.py
```

## 引用方式

本作品以 GitHub 公开论文形式发布，无 DOI、无期刊同行评审版本。如需引用，请注明仓库地址与版本标签：

> Sun, H. (2026). *Optimal Design of Buffon's Needle Experiment: Linearity of Expectation, a Domination Theorem, and Stereological Applications* (v1.0.0). GitHub: `haoyuesun09/buffon-optimal-experiment`.

## 许可

- 论文文本与图片：[CC BY 4.0](PAPER_LICENSE.md)（需署名）。
- 仿真与绘图代码：MIT（见 `LICENSE`）。
