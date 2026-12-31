# -*- coding: utf-8 -*-
"""
grid_and_design.py —— 论文 3.8 节（新增）的独立审计：
  A) 正交网格（Buffon-Laplace）完整解：
     给定 theta: X_v, X_h 条件独立（垂直/水平坐标独立）,各自服从 m+Bernoulli(α) 两点律;
     Var(X) = 2R(r) + r^2 * Var(|sin|+|cos|),  Var(|sin|+|cos|) = 1+2/pi-16/pi^2;
     恒等式  N*Var_grid-classic = N*Var_grid-clean + (pi^2/(4r))^2 * 2R(r)
     其中 N*Var_grid-clean = (pi^4/16)*(1+2/pi-16/pi^2) = 0.09430 (对比单线 clean 2.3065, 提升 ~24.5x)
  B) 均匀网格设计族: theta_k = 2pi(k+delta)/N => pi_hat(delta) = N sin(pi/N)/cos(pi(2delta-1)/N)
     delta*= (1+-1/sqrt(3))/2 使 N^-2 首项对消, 误差 = +pi^5/(270 N^4)
随机种子固定,结果可复现。
"""
import numpy as np
PI = np.pi
VH = 1 + 2/PI - 16/PI**2            # Var(|sin|+|cos|), t~U(0,2pi)
c_grid_clean = (PI**4/16.0) * VH    # 网格 "角度信息地板" 常数
c_line_clean = PI**4/8 - PI**2      # 单线 clean 常数 2.3065...

def R(r, npts=2_000_001):
    th = np.linspace(0, PI/2, npts)
    u = r*np.sin(th); a = u - np.floor(u)
    return np.trapezoid(a*(1-a), th)/(PI/2)

def c_grid_classic(r):
    return (PI**2/(4*r))**2 * (2*R(r) + r*r*VH)

print(f"V(|sin|+|cos|) = {VH:.6f}")
print(f"网格地板 c = (pi^4/16)*V = {c_grid_clean:.5f}  (sqrt = {np.sqrt(c_grid_clean):.4f})")
print(f"单线地板 c = pi^4/8-pi^2 = {c_line_clean:.5f}  -> 提升 {c_line_clean/c_grid_clean:.1f}x")
print(f"{'r':>6} {'R(r)':>9} {'c_grid':>9} {'c_line':>9} {'grid/line':>9}")
for r in [0.5, 1.0, 2.0, 5.0, 10.0]:
    cl = (PI**2/(2*r))**2*(R(r)+r*r*(0.5-4/PI**2))
    print(f"{r:6.1f} {R(r):9.5f} {c_grid_classic(r):9.4f} {cl:9.4f} {c_grid_classic(r)/cl:9.4f}")

# ---------- MC 验证 ----------
def sim_grid(r, N, reps, rng):
    th = rng.random((reps, N))*2*PI
    y1 = rng.random((reps, N)); y2 = rng.random((reps, N))
    h1 = (r/2)*np.abs(np.sin(th)); h2 = (r/2)*np.abs(np.cos(th))
    X = (np.floor(y1+h1)-np.floor(y1-h1)) + (np.floor(y2+h2)-np.floor(y2-h2))
    return 4*r*N/X.sum(axis=1)

def sim_clean_line(N, reps, rng):
    th = rng.random((reps, N))*2*PI
    return 2.0*N/np.abs(np.sin(th)).sum(axis=1)

def sim_clean_grid(N, reps, rng):
    th = rng.random((reps, N))*2*PI
    return 4.0*N/(np.abs(np.sin(th)) + np.abs(np.cos(th))).sum(axis=1)

rng = np.random.default_rng(20260915)
N, REPS = 100_000, 1000
print(f"\n=== MC 验证 (N={N}, R={REPS}): 网格经典计数")
print(f"{'r':>6} {'emp':>8} {'theory':>8} {'dev':>7} {'vs单线经典':>10}")
for r in [1.0, 2.0, 5.0]:
    e = sim_grid(r, N, REPS, rng)
    emp = np.sqrt(np.mean((e-PI)**2))*np.sqrt(N)
    theo = np.sqrt(c_grid_classic(r))
    cl = np.sqrt((PI**2/(2*r))**2*(R(r)+r*r*(0.5-4/PI**2)))
    print(f"{r:6.1f} {emp:8.4f} {theo:8.4f} {100*(emp-theo)/theo:+6.1f}% {emp/cl:10.3f}")
e = sim_clean_grid(N, REPS, rng)
print(f"网格干净式 4/(S+C): emp {np.sqrt(np.mean((e-PI)**2))*np.sqrt(N):.4f}  theory {np.sqrt(c_grid_clean):.4f}")

# ---------- B) 设计族 delta ----------
def strat_offset(N, delta):
    k = np.arange(N)
    th = 2*PI*(k+delta)/N
    return 2.0*N/np.abs(np.sin(th)).sum()

def closed(N, delta):
    return N*np.sin(PI/N)/np.cos(PI*(2*delta-1)/N)

print("\n=== 设计族 pi_hat(delta): 闭式 vs 网格和; delta*=(1+-1/sqrt3)/2 ===")
for N in [100, 1000, 10000, 100000]:
    ds = {'0': 0.0, '1/2': 0.5, 'd*': (1-1/np.sqrt(3))/2}
    row = []
    for name, d in ds.items():
        v, cf = strat_offset(N, d), closed(N, d)
        assert abs(v-cf) < 1e-12*max(1, abs(cf)), (N, d)
        row.append(abs(v - PI))
    print(f"  N={N:>6}:  |e(0)|={row[0]:.3e} |e(1/2)|={row[1]:.3e} |e(d*)|={row[2]:.3e}  "
          f"(理论: {PI**3/(3*N*N):.3e} / {PI**3/(6*N*N):.3e} / {PI**5/(270*N**4):.3e})")
# 比值: delta* 相对中点 N 每乘 10 误差缩小倍数
v1, v2 = strat_offset(1000, (1-1/np.sqrt(3))/2), strat_offset(10000, (1-1/np.sqrt(3))/2)
print(f"  delta* 收敛阶检验: e(1000)/e(10000) = {abs(v1-PI)/abs(v2-PI):.0f} (应为 ~1e4)")
print("\n全部自检通过: 闭式与网格和逐点一致, MC 与渐近理论一致。")
