# -*- coding: utf-8 -*-
"""
verify_final.py —— 论文全部理论断言的独立审计脚本 (v2)
覆盖：
  1) 短针闭式校验：R(r)=2r/pi - r^2/2，Var(X)=p(1-p)
  2) R(r) 与 c_classic(r) 的数值行为（-> 1/6；r>=1 单调下降）
  3) 过分散相变（定理 3.9）：Var(X)/E[X] 的精确扫描、临界值 r* 的唯一性与数值
  4) 闭式 PMF（引理 3.7/推论 3.8）对照蒙特卡洛（r=5 欠分散、r=10 过分散）
  5) 有效性（定理 3.11）：N*Var(Zbar) 经验值对照 0.094715
  6) 偏差量级：sqrt(N)*bias 是否可忽略（delta 方法适用性）
"""
import numpy as np

PI = np.pi
VS = 0.5 - 4/PI**2            # Var(sin t), t~U(0,pi/2)

def eres(r, npts=2_000_001):
    """R(r)=E[a(1-a)], a=frac(r sin t), t~U(0,pi/2)（高精度数值积分）."""
    th = np.linspace(0, PI/2, npts)
    u = r*np.sin(th)
    a = u - np.floor(u)
    return np.trapezoid(a*(1-a), th)/(PI/2)

def varX(r):
    return eres(r) + r*r*VS

def c_plain(r):
    return (PI**2/(2*r))**2 * varX(r)

print("== 1) 短针闭式校验 ==")
for r in [0.5, 1.0]:
    print(f"  r={r}: R(r) numeric {eres(r):.6f}  closed {2*r/PI - r*r/2:.6f}")
for r in [0.3, 0.5, 1.0]:
    vx = eres(r) + r*r*VS
    p = 2*r/PI
    print(f"  r={r}: Var(X) exact {vx:.6f}  binomial p(1-p) {p*(1-p):.6f}")

print("\n== 2) R(r) 与 c_classic(r) 的数值行为 ==")
print("  R(r) -> 1/6:", "  ".join(f"r={r}:{eres(r):.5f}" for r in (5, 10, 20, 50, 100, 200)))
rs = np.arange(2.0, 60.01, 0.1)
Rvals = np.array([eres(r) for r in rs])
print(f"  R(r) 单调 (r in [2,60], 步长0.1): {bool(np.all(np.diff(Rvals) > -1e-12))}, "
      f"min diff = {np.min(np.diff(Rvals)):.2e}")
rs2 = np.arange(1.0, 30.01, 0.05)
cs = np.array([c_plain(r) for r in rs2])
print(f"  c_classic(r) 单调下降 (r in [1,30]): {bool(np.all(np.diff(cs) < 0))}")
print(f"  c_clean = pi^4/8 - pi^2 = {PI**4/8 - PI**2:.5f}, sqrt = {np.sqrt(PI**4/8-PI**2):.4f}")
for r in [1, 1.5, 2, 3, 5, 10, 20]:
    print(f"    r={r:5.1f}: N*Var = {c_plain(r):8.4f}, RMSE*sqrtN = {np.sqrt(c_plain(r)):.4f}")

print("\n== 3) 过分散相变（定理 3.9）：D(r)=Var(X)/E[X] 扫描与 r* ==")
def D(r):
    return varX(r)/(2*r/PI)
grid = np.logspace(-2, 4, 6001)
Dg = np.array([D(r) for r in grid])
sgn = np.sign(Dg - 1.0)
crossings = np.where(np.diff(sgn) != 0)[0]
print(f"  扫描 r in [1e-2, 1e4]（6001 点）：D(r)-1 变号次数 = {len(crossings)}")
lo, hi = grid[crossings[0]], grid[crossings[0]+1]
for _ in range(80):
    mid = 0.5*(lo+hi)
    if D(mid) < 1.0:
        lo = mid
    else:
        hi = mid
rstar = 0.5*(lo+hi)
print(f"  临界值 r* = {rstar:.4f}   (D(r*-)={D(rstar-1e-6):.6f}, D(r*+)={D(rstar+1e-6):.6f})")
print(f"  大 r 渐近斜率 (pi/2)(1/2-4/pi^2) = {(PI/2)*VS:.5f}  （论文 0.14878）")
for r in [5.0, 10.0]:
    print(f"    r={r:4.1f}: Var={varX(r):.4f}  E[X]={2*r/PI:.4f}  D={D(r):.4f} "
          f"({'欠' if D(r)<1 else '过'}分散)")
print(f"  r<=1 解析: D(r) = 1 - 2r/pi < 1 恒成立（短针恒欠分散）")

print("\n== 4) 闭式 PMF 对照蒙特卡洛（N=3e6）==")
rng = np.random.default_rng(2026)
def pmf_closed(r, kmax, npts=400_001):
    """P(X=k) = (2/pi)∫ [1{m=k}(1-f) + 1{m=k-1} f] dt."""
    th = np.linspace(0, PI/2, npts)
    a = r*np.sin(th)
    m = np.floor(a).astype(int)
    f = a - m
    p = np.zeros(kmax+1)
    for k in range(kmax+1):
        p[k] = np.mean(np.where(m == k, 1-f, 0.0) + np.where(m == k-1, f, 0.0))
    return p
for r in [5.0, 10.0]:
    N = 3_000_000
    y = rng.random(N)
    th = rng.random(N)*(PI/2)
    X = np.floor(y + (r/2)*np.sin(th)) - np.floor(y - (r/2)*np.sin(th))
    kmax = int(np.ceil(r)) + 2
    ptheo = pmf_closed(r, kmax)
    pemp = np.bincount(X.astype(int), minlength=kmax+1)[:kmax+1]/N
    tvd = 0.5*np.abs(ptheo - pemp).sum()
    print(f"  r={r:4.1f}: Var(X) 经验 {X.var():.4f} / 精确 {varX(r):.4f} | "
          f"E[X] 经验 {X.mean():.4f} / 精确 {2*r/PI:.4f} | PMF 总变差距离 {tvd:.5f}")
    print(f"        P(X=k) 理论 {np.round(ptheo, 4)}")
    print(f"        P(X=k) 经验 {np.round(pemp, 4)}")

print("\n== 5) 有效性（定理 3.11）：N*Var(Zbar) 对照 0.094715 ==")
N, reps = 100_000, 3000
means = []
for _ in range(reps):
    th = rng.random(N)*(PI/2)
    means.append(np.sin(th).mean())      # 每次独立重复的 Zbar
print(f"  N*Var(Zbar): 经验 {N*np.var(means, ddof=1):.6f}  理论 {VS:.6f}")

print("\n== 6) 偏差量级：sqrt(N)*bias（delta 方法适用性）==")
N, reps = 200_000, 200
def classic_est(r):
    y = rng.random(N)
    s = np.sin(rng.random(N)*(PI/2))
    X = np.floor(y + (r/2)*s) - np.floor(y - (r/2)*s)
    return 2*r/X.mean()

for name, gen in [("clean", lambda: 2/np.abs(np.sin(rng.random(N)*2*PI)).mean()),
                  ("classic r=1", lambda: classic_est(1.0)),
                  ("classic r=10", lambda: classic_est(10.0))]:
    ests = np.array([gen() for _ in range(reps)])
    b = (ests.mean() - PI)*np.sqrt(N)
    rm = np.sqrt(np.mean((ests-PI)**2))*np.sqrt(N)
    print(f"  {name:>12}: sqrt(N)*bias = {b:+.4f}   sqrt(N)*RMSE = {rm:.4f}")
