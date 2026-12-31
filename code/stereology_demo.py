# -*- coding: utf-8 -*-
"""
stereology_demo.py —— 论文 4.3 节：数字化平行线长度估计实验
把 4.1 节的立体学公式 L = (pi/2) d I 在完全可控的数值环境里检验：
  - 5 个数字"标本"（圆 / 正弦波 / 平滑随机曲线 / Koch 分形曲线 / 叶脉网络），真长已知
  - 平行线族 = 随机方向 + 随机偏移；交点数用线段投影精确计数（无离散化误差）
  - 实验 A（表 4.1）：固定方向 vs 8 方向平均 —— 验证各向同性假设的作用
  - 实验 B（表 4.2）：d 越小（交点越多）误差如何标度
输出：print 表格 + plot_stereology.png（图 4.1）
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PI = np.pi
rng = np.random.default_rng(20260913)

# ---------------- 标本构造（每个标本 = 若干条 fine 折线）----------------
def circle(R=1.0, M=20001):
    t = np.linspace(0, 2*PI, M)
    return [R*np.stack([np.cos(t), np.sin(t)], axis=1)]

def sinusoid(A=0.8, k=3.0, W=4.0, M=40001):
    x = np.linspace(0, W, M)
    return [np.stack([x, A*np.sin(k*x)], axis=1)]

def random_fourier(W=4.0, M=40001):
    freqs = np.array([1.0, 2.7, 4.3, 7.1, 11.3])
    amps = np.array([0.50, 0.35, 0.22, 0.12, 0.06])
    phas = rng.random(5)*2*PI
    x = np.linspace(0, W, M)
    y = np.zeros_like(x)
    for f, a, p in zip(freqs, amps, phas):
        y += a*np.sin(f*x + p)
    return [np.stack([x, y], axis=1)]

def koch(order=5, base=3.0):
    """标准 Koch 曲线，基线长 base。真长 = base*(4/3)^order（精确）。"""
    pts = np.array([[0.0, 0.0], [base, 0.0]])
    for _ in range(order):
        a = pts[:-1]; b = pts[1:]
        v = (b - a)/3.0
        p1 = a + v
        p3 = a + 2*v
        ang = np.arctan2(v[:, 1], v[:, 0]) + PI/3
        ln = np.hypot(v[:, 0], v[:, 1])
        p2 = p1 + ln[:, None]*np.stack([np.cos(ang), np.sin(ang)], axis=1)
        new = np.empty((4*(len(pts)-1)+1, 2))
        n_seg = len(pts)-1
        new[0:4*n_seg:4] = a
        new[1:4*n_seg:4] = p1
        new[2:4*n_seg:4] = p2
        new[3:4*n_seg:4] = p3
        new[-1] = pts[-1]
        pts = new
    return [pts]

def leaf_vein():
    """叶脉网络：主脉 + 两侧各 6 条二次 Bezier 侧脉（叶形轮廓内）。"""
    parts = [np.linspace([0, 0], [4, 0], 2001)]
    for i in range(1, 7):
        x0 = 4.0*i/7.0
        for sgn in (+1, -1):
            tip = np.array([x0 + 0.75, sgn*(0.45 + 0.28*np.sin(PI*i/7))])
            ctrl = np.array([x0 + 0.15, sgn*(0.42 + 0.30*np.sin(PI*i/7))])
            t = np.linspace(0, 1, 401)[:, None]
            pts = (1-t)**2*np.array([x0, 0.0]) + 2*t*(1-t)*ctrl + t**2*tip
            parts.append(pts)
    return parts

def polylen(parts):
    return sum(np.hypot(*(p[1:] - p[:-1]).T).sum() for p in parts)

def tv_y(parts):
    """竖直方向总变差 sum|dy|（固定水平线族的期望交点数 = TV_y/d）。"""
    return sum(np.abs(np.diff(p[:, 1])).sum() for p in parts)

# ---------------- 交点精确计数 ----------------
def count_intersections(parts, d, phi, offset):
    n = np.array([-np.sin(phi), np.cos(phi)])
    total = 0
    for p in parts:
        u = p @ n - offset
        a = np.minimum(u[:-1], u[1:])/d
        b = np.maximum(u[:-1], u[1:])/d
        c = np.ceil(b) - np.floor(a) - 1          # 严格穿越的网格线条数
        total += np.maximum(c, 0).sum()
    return int(total)

def crossing_points(parts, d, phi, offset):
    """图用：返回所有交点坐标。"""
    n = np.array([-np.sin(phi), np.cos(phi)])
    pts = []
    for p in parts:
        u = p @ n - offset
        a = u[:-1]; b = u[1:]
        lo = np.minimum(a, b); hi = np.maximum(a, b)
        k0 = np.floor(lo/d).astype(int) + 1
        k1 = np.ceil(hi/d).astype(int) - 1
        seg = np.arange(len(a))
        for k in range(k0.min(), k1.max()+1):
            m = (k >= k0[seg]) & (k <= k1[seg])
            if not m.any():
                continue
            ua, ub = a[m], b[m]
            denom = (ub - ua)
            t = np.where(np.abs(denom) > 1e-15, (k*d - ua)/np.where(np.abs(denom) > 1e-15, denom, 1.0), 0.0)
            pts.append(p[:-1][m] + t[:, None]*(p[1:][m] - p[:-1][m]))
    return np.vstack(pts) if pts else np.zeros((0, 2))

# ---------------- 实验 ----------------
specs = [("circle", circle(), None),
         ("sinusoid", sinusoid(), None),
         ("random curve", random_fourier(), None),
         ("Koch curve", koch(), 3.0*(4/3)**5),
         ("leaf veins", leaf_vein(), None)]

def relerr_stats(parts, L, d, J, reps=60, fixed=False):
    errs = []
    for _ in range(reps):
        Is = []
        for _j in range(J):
            phi = 0.0 if fixed else rng.random()*PI
            off = rng.random()*d
            Is.append(count_intersections(parts, d, PI*0 + phi if fixed else phi, off))
            if fixed:
                break
        I = np.mean(Is)
        errs.append((PI/2)*d*I/L - 1.0)
    return 100*np.mean(errs), 100*np.std(errs, ddof=1)

print("== 实验 A（表 4.1）: d = L/20；固定水平方向 vs 8 方向平均（60 次实现）==")
print(f"{'specimen':>13} {'L_true':>8} {'d':>7} {'2L/(pi d)':>9} | {'fixed bias% th':>14} {'fixed bias% emp':>15} | {'rot8 err% emp':>13}")
rowsA = []
for name, parts, Lfix in specs:
    L = Lfix if Lfix else polylen(parts)
    d = L/20.0
    EI = 2*L/(PI*d)
    bias_th = 100*((PI/2)*tv_y(parts)/L - 1.0)
    m0, s0 = relerr_stats(parts, L, d, 1, fixed=True)
    m8, s8 = relerr_stats(parts, L, d, 8)
    rowsA.append((name, L, d, EI, bias_th, m0, s0, m8, s8))
    print(f"{name:>13} {L:8.3f} {d:7.4f} {EI:9.2f} | {bias_th:+13.1f}% {m0:+8.1f} ± {s0:4.1f}% | {m8:+6.1f} ± {s8:4.1f}%")

print("\n== 实验 B（表 4.2）: 正弦波标本，J=16 方向平均，d 变化（60 次实现）==")
print(f"{'d':>10} {'2L/(pi d)':>10} {'mean err%':>10} {'sd err%':>8}")
parts = sinusoid()
L = polylen(parts)
rowsB = []
for q in [10, 20, 40, 80]:
    d = L/q
    m, s = relerr_stats(parts, L, d, 16)
    EI = 2*L/(PI*d)
    rowsB.append((q, d, EI, m, s))
    print(f"{d:10.4f} {EI:10.2f} {m:+10.2f} {s:8.2f}")

print("\n== 实验 C（表 4.3）: 正弦波标本，d = L/40，J 方向数变化（200 次实现）==")
print(f"{'J':>4} {'J*sd^2':>8} {'mean err%':>10} {'sd err%':>8}")
rowsC = []
for J in [1, 2, 4, 8, 16, 32]:
    m, s = relerr_stats(parts, L, L/40.0, J, reps=200)
    rowsC.append((J, m, s))
    print(f"{J:4d} {J*s*s:8.1f} {m:+10.2f} {s:8.2f}")

# ---------------- 图 4.1 ----------------
# 注意：直接复用 specimens 实例（不重新生成），保证图中的标本与表 4.1 完全一致
fig, axes = plt.subplots(2, 2, figsize=(9.6, 7.2))
panels = [s for s in specs if s[0] != "Koch curve"]
for ax, (name, parts, Lfix) in zip(axes.ravel(), panels):
    L = Lfix if Lfix else polylen(parts)
    d = L/20.0
    phi = rng.random()*PI
    off = rng.random()*d
    for p in parts:
        ax.plot(p[:, 0], p[:, 1], color="#25547e", lw=1.1)
    # 网格线
    n = np.array([-np.sin(phi), np.cos(phi)])
    P = np.vstack(parts)
    u = P @ n
    ks = np.arange(np.floor((u.min()-off)/d), np.ceil((u.max()-off)/d)+1)
    c, s = np.cos(phi), np.sin(phi)
    span = P[:, 0].max() - P[:, 0].min() + P[:, 1].max() - P[:, 1].min() + 2
    cen = P.mean(axis=0)
    for k in ks:
        base = cen + n*(k*d + off)
        t = np.linspace(-span, span, 10)
        line = base[None, :] + np.stack([c*np.ones_like(t), s*np.ones_like(t)], axis=1)*t[:, None]
        ax.plot(line[:, 0], line[:, 1], color="#bbbbbb", lw=0.7, zorder=0)
    X = crossing_points(parts, d, phi, off)
    ax.plot(X[:, 0], X[:, 1], "o", ms=3.2, color="#d62728", zorder=3)
    I = len(X)
    Lest = (PI/2)*d*I
    ax.set_title(f"{name}:  I={I},  L_est={(PI/2)*d*I:.2f} vs L_true={L:.2f}", fontsize=10)
    ax.set_aspect("equal")
    ax.set_xticks([]); ax.set_yticks([])
fig.suptitle("Digital parallel-line length estimation  (one random grid per panel)", fontsize=11)
fig.tight_layout()
fig.savefig("plot_stereology.png", dpi=130)
print("\nSaved: plot_stereology.png")
