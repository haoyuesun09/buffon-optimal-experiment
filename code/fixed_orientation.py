"""Fixed-orientation (dart-throwing) Buffon needles.

Analytical result: if the needle's angle relative to the line family is locked at a
fixed alpha, both estimators satisfy pi_hat -> 2/|sin(alpha)|, independent of r=L/d.
The unique unbiased angle is alpha* = arcsin(2/pi) ~= 39.5402 deg.

Randomised variants (aim direction random, needle spin random, or radial aiming with
rotationally symmetric landing) restore theta ~ uniform and hence pi_hat -> pi.

Fixed seed, one command:  python fixed_orientation.py
"""
import numpy as np

SEED = 20261213
N = 2_000_000
D = 1.0
L = 0.8
R = L / D
rng = np.random.default_rng(SEED)

ALPHA_STAR = np.arcsin(2 / np.pi)


def estimate(theta, y):
    """pi_hat = 2r / crossing fraction; theta = needle angle vs lines, y = distance to nearest line."""
    p = np.mean(y <= (L / 2) * np.abs(np.sin(theta)))
    return 2 * R / p, p


y = rng.uniform(0, D / 2, N)

print("=== A. Locked orientation theta = alpha: pi_hat = 2/|sin(alpha)| ===")
print(f"{'alpha(deg)':>10} {'mu=|sin a|':>12} {'pi_hat(analytic)':>17} {'pi_hat(MC)':>12} {'rel.bias(MC)':>14}")
angles = [5, 10, 15, 20, 25, 30, 35, 40, 45, 60, 75, 90]
for deg in angles + [np.rad2deg(ALPHA_STAR)]:
    a = np.deg2rad(deg)
    ana = 2 / abs(np.sin(a))
    mc, _ = estimate(np.full(N, a), y)
    print(f"{deg:10.4f} {abs(np.sin(a)):12.6f} {ana:17.5f} {mc:12.5f} {(mc/np.pi-1)*100:13.2f}%")

print()
print(f"Unbiased angle alpha* = arcsin(2/pi) = {ALPHA_STAR:.9f} rad = {np.rad2deg(ALPHA_STAR):.6f} deg")
print(f"Check: |sin(alpha*)| = {abs(np.sin(ALPHA_STAR)):.9f}, 2/pi = {2/np.pi:.9f}")

print()
print("=== B. Randomised variants restore unbiasedness ===")
variants = {
    "aim fixed 10 deg, spin uniform": np.deg2rad(10) + rng.uniform(0, np.pi, N),
    "aim fixed 90 deg, spin uniform": np.deg2rad(90) + rng.uniform(0, np.pi, N),
    "aim uniform, needle locked to aim": rng.uniform(0, np.pi, N),
    "radial aim, rotationally symmetric landing": rng.uniform(0, 2 * np.pi, N),
}
for name, theta in variants.items():
    mc, _ = estimate(theta, y)
    print(f"{name:46s} pi_hat(MC) = {mc:.5f}  rel.bias = {(mc/np.pi-1)*100:+.3f}%")

print()
print("=== C. Radial aim toward a distant observer on one side ===")
x = rng.uniform(50, 51, N)
yy = rng.uniform(-1, 1, N)
theta_radial = np.arctan2(-yy, -x)
mc, _ = estimate(theta_radial, rng.uniform(0, D / 2, N))
print(f"observer far to one side: pi_hat(MC) = {mc:.3f} (large positive bias)")

print()
print("=== D. Duality with stereology (Section 4.3) ===")
print("Both biases have the form mu_u / mu_eff - 1:")
print("  dart throwing:     mu_eff = |sin(alpha)|")
print("  fixed-direction slicing: mu_eff = TV_y / L")
print(f"alpha = 90 deg: dart pi_hat = 2.0000, relative bias = {(2/np.pi-1)*100:.2f}%")
print("sinusoid fixed slice: relative bias = +25.9% (Table 4.1)")
