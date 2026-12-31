# -*- coding: utf-8 -*-
"""
论文第 3 章：最优布丰实验 —— 估计量方差比较与最优设计 (v3, 精确理论版)
要点：
  - 长针方差用精确分解 Var(X)=E[a(1-a)] + r^2 Var(sin t)（t~U(0,pi/2)），无 Poisson 近似
  - 恒等式：N*Var_classic = N*Var_clean + (pi^2/(2r))^2 * E[a(1-a)]  (classic 恒不反超 clean)
  - 控制变量：oracle 有增益（需已知 2/pi，循环）；pilot 自估净亏损 sqrt(2)（定理 3.6）
  - 分层采样闭式 pi_strat = N*sin(pi/N)，误差 -pi^3/(6N^2)（= 阿基米德割圆术）
  v3 变更：
  - 交点计数改用精确 O(1) 公式 X = floor(y+h) - floor(y-h)（与原 O(r) 逐线判定分布相同）
  - 主实验重复次数 R: 60 -> 300（RMSE 经验值的相对标准误降至约 4%）
  - 表 3.1/3.3/3.4 汇总用高精度重复（R=1000~2000，分块生成）；扫描与图用 R=300
估计量：
  1) clean       : pi_hat = 2N / sum |sin theta_i|
  2) clean_strat : 确定性等分角度网格（中点法）= 数值积分
  3) clean_anti  : 对偶采样（验证对偶无效引理）
  4) classic(r)  : 经典压线计数 pi_hat = 2r/Xbar, 允许 L>d 多交点
  5) classic_pilot(r) : pilot 控制变量（定理 3.6）
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PI = np.pi
np.random.seed(20260830)

D = 1.0
Ns = np.array([100, 300, 1000, 3000, 10000, 30000, 100000], dtype=int)
R = 300

# ---------- 精确理论 ----------
vs = 0.5 - (2.0/PI)**2          # Var(sin t), t~U(0,pi/2)；亦即 Var(|sin t|), t~U(0,2pi)
c_clean = (PI**4/4.0)*vs        # = pi^4/8 - pi^2  (clean 的 N*Var 常数)

def E_resid(r, npts=2_000_001):
    """R(r)=E[a(1-a)], a = frac(r*sin t), t~U(0,pi/2).
    r<=1 闭式: 2r/pi - r^2/2 (校验用)."""
    th = np.linspace(0, PI/2, npts)
    u = r*np.sin(th)
    a = u - np.floor(u)
    return np.trapezoid(a*(1.0-a), th)/(PI/2.0)

def var_X_exact(r):
    """单针交点数方差（对 t 与 y 联合）."""
    er = 2.0*r/PI - 0.5*r*r if r <= 1.0 else E_resid(r)
    return er + r*r*vs, er

def c_classic(r):
    """N * Var(pi_hat_classic) 的渐近常数（delta 方法，精确）."""
    vx, er = var_X_exact(r)
    return (PI**2/(2.0*r))**2 * vx, er

# ---------- 模拟 ----------
def est_clean(N, R, rng):
    theta = rng.random((R, N))*2*PI
    s = np.abs(np.sin(theta))
    return 2.0*N/s.sum(axis=1)

def est_clean_strat(N):
    k = np.arange(N)
    theta = 2*PI*(k+0.5)/N
    return 2.0*N/np.abs(np.sin(theta)).sum()

def est_clean_anti(N, R, rng):
    """N 个对偶样本 = (theta, theta+pi) 成对：|sin| 完全复制，有效样本减半。"""
    m = N//2
    theta = rng.random((R, m))*2*PI
    s = np.abs(np.sin(theta))
    return 2.0*N/np.concatenate([s, s], axis=1).sum(axis=1)

def est_classic(r, N, R, rng):
    """经典压线计数。交点数精确公式：X = floor(y+h) - floor(y-h),
    y~U(0,d) 为中心垂直坐标, h=(r/2)|sin t| 为半跨度（d=1）。"""
    y = rng.random((R, N))
    th = rng.random((R, N))*2*PI
    h = (r*D/2.0)*np.abs(np.sin(th))
    X = np.floor(y + h) - np.floor(y - h)
    return 2.0*r*N/X.sum(axis=1)

def est_classic_pilot(r, N, R, rng):
    """诚实 CV：beta=r 已知, 但 mu_Z=2/pi 未知 -> 前半样本 Z 均值做 pilot.
    定理 3.6：Var = 2 Var(X)/N，恒为 sqrt(2) 倍亏损。"""
    m = N//2
    y = rng.random((R, N))
    th = rng.random((R, N))*2*PI
    h = (r*D/2.0)*np.abs(np.sin(th))
    X = np.floor(y + h) - np.floor(y - h)
    Z = np.abs(np.sin(th))
    p_cv = X[:, m:].mean(axis=1) - r*(Z[:, m:].mean(axis=1) - Z[:, :m].mean(axis=1))
    p_cv = np.clip(p_cv, 1e-9, None)
    return 2.0*r/p_cv

def boot_se(x):
    """RMSE 的解析标准误（CLT + (est-pi)^2 的样本峰度）:
    se(RMSE) = RMSE * sqrt((k-1)/R) / 2。与 bootstrap 一致（k~3），对重尾更透明。"""
    d2 = (np.asarray(x) - PI)**2
    m2 = d2.mean()
    kap = (d2**2).mean()/m2**2
    return float(np.sqrt(m2)*np.sqrt(max(kap - 1.0, 0.0)/len(x))/2)

# ---------- 理论常数表 ----------
print("=== 精确理论: N*Var 常数与差距 ===")
print(f"clean: c = {c_clean:.5f}  (sqrt = {np.sqrt(c_clean):.4f})")
print(f"{'r':>6} {'c_classic':>10} {'sqrt':>7} {'R(r)':>9} {'差 c-cclean':>12}")
for r in [0.2, 0.5, 1.0, 1.5, 2.0, 3.0, 5.0, 10.0, 20.0]:
    cc, er = c_classic(r)
    print(f"{r:6.1f} {cc:10.4f} {np.sqrt(cc):7.4f} {er:9.5f} {cc-c_clean:12.5f}")

# ---------- 主扫描 ----------
rng = np.random.default_rng(20260830)
methods = ["clean", "classic_r0.5", "classic_r1.0", "classic_r2.0", "classic_r5.0", "classic_r10.0"]
results = {N: {} for N in Ns}
for N in Ns:
    results[N]["clean"] = est_clean(N, R, rng)
    for r in [0.5, 1.0, 2.0, 5.0, 10.0]:
        results[N][f"classic_r{r}"] = est_classic(r, N, R, rng)

def rmse(a): return np.sqrt(np.mean((np.asarray(a) - PI)**2))

print(f"\n=== sqrt(N)*RMSE (经验, R={R}) ===")
print(f"{'N':>8} | " + " | ".join(f"{m:>13}" for m in methods))
for N in Ns:
    vals = " | ".join(f"{rmse(results[N][m])*np.sqrt(N):13.4f}" for m in methods)
    print(f"{N:>8} | {vals}")
print("理论常数:  " + " | ".join(
    f"{(np.sqrt(c_clean) if m=='clean' else np.sqrt(c_classic(float(m.split('r')[1]))[0])):13.4f}"
    for m in methods))

# ---------- pilot CV（定理 3.6: RMSE ratio -> sqrt(2)）----------
def chunked(fn, R2, chunk=250, seed0=0):
    out = []
    done = 0
    while done < R2:
        r_ = min(chunk, R2 - done)
        out.append(fn(r_, np.random.default_rng(seed0 + done)))
        done += r_
    return np.concatenate(out)

print(f"\n=== pilot CV vs plain classic: RMSE ratio should = sqrt(2) = 1.414 (N=5e4, R=1000) ===")
N0 = 50000
for r0 in [1.0, 2.0, 5.0]:
    plain = chunked(lambda r_, g: est_classic(r0, N0, r_, g), 1000, seed0=3100)
    pilot = chunked(lambda r_, g: est_classic_pilot(r0, N0, r_, g), 1000, seed0=7700)
    rp, rt = rmse(plain)*np.sqrt(N0), rmse(pilot)*np.sqrt(N0)
    print(f"  r={r0:4.1f}: plain={rp:.4f}  pilot={rt:.4f}  ratio={rt/rp:.3f}")

# ---------- 对偶引理: anti(N) ≡ clean(N/2)（同一批样本）----------
print(f"\n=== Lemma 3.4: anti(N)≡clean(N/2); sqrt(N)*RMSE(anti) 理论 = sqrt(2)*1.519=2.148 (R=1000) ===")
for N in [1000, 10000, 100000]:
    m = N//2
    theta = np.random.default_rng(21 + N).random((1000, m))*2*PI
    s = np.abs(np.sin(theta))
    anti = 2.0*N/np.concatenate([s, s], axis=1).sum(axis=1)   # N 个对偶
    half = 2.0*m/s.sum(axis=1)                                # N/2 独立（同批）
    print(f"  N={N:>6}: max|anti-clean(N/2)|={np.max(np.abs(anti-half)):.2e}  "
          f"sqrt(N)*RMSE(anti)={rmse(anti)*np.sqrt(N):.4f}  同批clean(N/2)={rmse(half)*np.sqrt(N):.4f}")

# ---------- 高精度汇总（表 3.1 用,R=5000）----------
print(f"\n=== 表 3.1 高精度汇总（N=1e5, R=5000）: method | emp | se | theory | rel.dev | bias*sqrt(N) ===")
N = 100000
for m in methods:
    if m == "clean":
        e = chunked(lambda r_, g: est_clean(N, r_, g), 5000, seed0=1000)
        theo = np.sqrt(c_clean)
    else:
        r = float(m.split("r")[1])
        e = chunked(lambda r_, g: est_classic(r, N, r_, g), 5000, seed0=2000)
        theo = np.sqrt(c_classic(r)[0])
    emp, se = rmse(e)*np.sqrt(N), boot_se(e)*np.sqrt(N)
    bias = e.mean() - PI
    print(f"{m:>13} | {emp:7.3f} ±{se:5.3f} | {theo:7.3f} | {100*(emp-theo)/theo:+6.1f}% | {bias*np.sqrt(N):+.4f}")

# ---------- 分层闭式 ----------
print("\n=== 分层闭式 pi_strat = N sin(pi/N) ===")
for N in Ns:
    val = est_clean_strat(N)
    cf = N*np.sin(PI/N)
    err = abs(val - PI)
    print(f"  N={N:>6}: strat={val:.10f}  Nsin(pi/N)={cf:.10f}  |err|={err:.3e}  pi^3/6N^2={PI**3/(6*N*N):.3e}")

# Richardson 外推（3.6 节结论 4）
print("\n=== Richardson 外推 pi_R = (4 pi_{2N} - pi_N)/3, 误差应 ~ pi^5/(480 N^4) ===")
for N in [100, 1000, 10000]:
    val = (4*est_clean_strat(2*N) - est_clean_strat(N))/3
    print(f"  N={N:>6}: pi_R={val:.12f}  |err|={abs(val-PI):.3e}  pi^5/480N^4={PI**5/(480*N**4):.3e}")

# ---------- 绘图 ----------
plt.rcParams.update({"font.size": 11, "figure.dpi": 130})

fig, ax = plt.subplots(figsize=(7.2, 4.6))
for m, c, lab in [("clean", "C0", "clean (angle-average)"),
                  ("classic_r0.5", "C1", "classic r=0.5"),
                  ("classic_r1.0", "C2", "classic r=1.0"),
                  ("classic_r5.0", "C6", "classic r=5"),
                  ("classic_r10.0", "C3", "classic r=10")]:
    means = [results[N][m].mean() for N in Ns]
    ax.plot(Ns, means, marker="o", color=c, label=lab)
strat = [est_clean_strat(N) for N in Ns]
ax.plot(Ns, strat, marker="s", color="C4", ls="--", label="stratified = N sin(pi/N)")
ax.axhline(PI, color="k", lw=1.2, ls=":", label="pi (truth)")
ax.set_xscale("log"); ax.set_xlabel("N"); ax.set_ylabel("Estimate of pi")
ax.set_title("Fig.1  Convergence of estimators")
ax.legend(fontsize=9); ax.grid(alpha=0.3)
fig.tight_layout(); fig.savefig("plot_convergence.png", dpi=130); plt.close(fig)

fig, ax = plt.subplots(figsize=(7.2, 4.6))
styles = [("clean", "C0", "clean"),
          ("classic_r0.5", "C1", "classic r=0.5"),
          ("classic_r1.0", "C2", "classic r=1"),
          ("classic_r5.0", "C6", "classic r=5"),
          ("classic_r10.0", "C3", "classic r=10")]
for m, c, lab in styles:
    errs = [rmse(results[N][m]) for N in Ns]
    ax.plot(Ns, errs, marker="o", color=c, label=lab + " (MC)")
    if m == "clean":
        ax.plot(Ns, np.sqrt(c_clean/Ns), ls="--", color=c, lw=1.4, label=lab + " (exact theory)")
    else:
        r = float(lab.split("=")[1])
        ax.plot(Ns, np.sqrt(c_classic(r)[0]/Ns), ls="--", color=c, lw=1.2)
strat_err = [abs(est_clean_strat(N) - PI) for N in Ns]
ax.plot(Ns, strat_err, color="C4", marker="s", ls=":", label="stratified error (exact, O(N^-2))")
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel("N"); ax.set_ylabel("RMSE of pi_hat")
ax.set_title("Fig.2  RMSE vs N: exact theory lines")
ax.legend(fontsize=8); ax.grid(alpha=0.3, which="both")
fig.tight_layout(); fig.savefig("plot_variance.png", dpi=130); plt.close(fig)

print("\nSaved: plot_convergence.png, plot_variance.png")
