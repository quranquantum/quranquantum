#!/usr/bin/env python3
"""Second set of checks for Section 4 (the T axis) of
'Folding the 11D Saturated Tesseract'.  Exact arithmetic except check 13
(numerical integration).  Run:  python3 fold_time_axis_checks_2.py
Every line prints PASS or FAIL.
"""
from fractions import Fraction as F
from math import gcd, pi, log, log10, sin, cos
import itertools

fails = 0
def check(name, ok, detail=""):
    global fails
    print(("PASS  " if ok else "FAIL  ") + name + (("  " + detail) if detail else ""))
    if not ok:
        fails += 1

# 1. A024916: a(n) = sum k*floor(n/k); a(27) = 604 and reached at no other n up to 5000
def a024916(n): return sum(k * (n // k) for k in range(1, n + 1))
check("A024916(27) = 604", a024916(27) == 604)
check("604 reached at no other n <= 2000", [n for n in range(1, 2001) if a024916(n) == 604] == [27])

# 2. A229816(24) = 1322: partitions of n in which, if the number of parts is k, then k is not a part
def partitions(n, maxpart=None):
    if maxpart is None: maxpart = n
    if n == 0:
        yield ()
        return
    for p in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - p, p):
            yield (p,) + rest
def a229816(n):
    return sum(1 for p in partitions(n) if len(p) not in p)
check("A229816(24) = 1322", a229816(24) == 1322, "(counted directly)")
check("1322 - 604 = 718", 1322 - 604 == 718)
check("604 - 718 = -114 (the recoil)", 604 - 718 == -114)

# 3. The terms k*floor(n/k): equal to n at the divisors
for n in (24, 27):
    t = [k * (n // k) for k in range(1, n + 1)]
    eq = [k for k in range(1, n + 1) if t[k - 1] == n]
    print("      n=%d: sum = %d; terms equal to n at k = %s" % (n, sum(t), eq))
t24 = [k * (24 // k) for k in range(1, 25)]
t27 = [k * (27 // k) for k in range(1, 28)]
check("n=24: terms equal 24 at all 8 divisors of 24",
      [k for k in range(1, 25) if t24[k-1] == 24] == [1, 2, 3, 4, 6, 8, 12, 24])
check("n=27: terms equal 27 at only 4 values (1, 3, 9, 27)",
      [k for k in range(1, 28) if t27[k-1] == 27] == [1, 3, 9, 27])

# 4. The cycle, the recoils and the rotation number
check("lcm(24,27) = 216", 24 * 27 // gcd(24, 27) == 216)
check("216 / gcd(114,216) = 36 recoils", 216 // gcd(114, 216) == 36)
check("36 x 114 = 4104 = 19 x 216", 36 * 114 == 4104 == 19 * 216)
check("114/216 = 19/36", F(114, 216) == F(19, 36))
check("19/36 = 1/2 + 1/36", F(19, 36) == F(1, 2) + F(1, 36))
shift = 0; seen = []
while shift not in seen:
    seen.append(shift); shift = (shift + 114) % 216
check("the state shifted by 114 mod 216 returns after 36 steps", len(seen) == 36)

# 5. Farey sequence: order at which 19/36 first appears, neighbours
def farey(n): return sorted({F(a, b) for b in range(1, n + 1) for a in range(0, b + 1)})
first = next(n for n in range(1, 60) if F(19, 36) in farey(n))
check("19/36 first appears in Farey order 36", first == 36)
f36 = farey(36); i = f36.index(F(19, 36))
check("neighbours of 19/36 in order 36 are 10/19 and 9/17", (f36[i-1], f36[i+1]) == (F(10, 19), F(9, 17)))
check("10/19 and 9/17 are Farey neighbours of 19/36 (determinant 1 each side)",
      abs(19 * 19 - 36 * 10) == 1 and abs(9 * 36 - 19 * 17) == 1)
check("mediant of 10/19 and 9/17 is 19/36", F(10 + 9, 19 + 17) == F(19, 36))
check("|F_36| = 397 and |F_39| = 475", (len(f36), len(farey(39))) == (397, 475))
check("Farey order 12 has 47 terms", len(farey(12)) == 47)

# 6. Gear angles and turns in 216 ticks
for N in (24, 27, 36):
    print("      gear %d: %s deg per step; turns in 216 ticks = %s; 114 ticks = %s deg"
          % (N, F(360, N), F(216, N), (114 % N) * F(360, N)))
check("gear of 24 turns 9 times, of 27 8 times, of 36 6 times in 216 ticks",
      (216 // 24, 216 // 27, 216 // 36) == (9, 8, 6))
check("114 ticks of the gear of 24 = 270 deg beyond whole turns", (114 % 24) * F(360, 24) == 270)

# 7. Conversion A2: 216 ticks = 180 deg
tick = F(180, 216)
check("A2: tick = 5/6 deg and a circle is 432 ticks", tick == F(5, 6) and 360 / tick == 432)
check("A2: 114 ticks = 95 deg", 114 * tick == 95)
check("A2: 4104 ticks = 9.5 circles", F(4104, 432) == F(19, 2))
orb = sorted({(k * 95) % 180 for k in range(0, 36)})
check("A2: orbit of the shift mod 180 has 36 points, 5 deg apart", len(orb) == 36 and all(b - a == 5 for a, b in zip(orb, orb[1:])))
check("A2: 36 deg is not on that orbit", 36 not in orb)
orb1 = sorted({(k * 114) % 180 for k in range(0, 60)})
print("      (1 deg per tick instead: %d points, spacing %d; 36 in orbit: %s; 4104 ticks = %s circles)"
      % (len(orb1), orb1[1] - orb1[0], 36 in orb1, F(4104, 360)))

# 8. The axis shift (degrees) and the 261 values
check("axis 36 -> 216 is 180 deg long; five steps of 36", 216 - 36 == 180 == 5 * 36)
check("261 values from 37 to 297: 297 - 37 + 1 = 261 and 36 + 261 = 297", 297 - 37 + 1 == 261 and 36 + 261 == 297)

# 9. The spiral and 990
check("990 = 27.5 x 36 = 27 x 36 + 18", F(990, 36) == F(55, 2) and 27 * 36 + 18 == 990)
check("36 = (990 - 18) / 27", (990 - 18) // 27 == 36)
check("990 = 9 x 10 x 11 = 2.75 x 360", 9 * 10 * 11 == 990 and F(990, 360) == F(11, 4))
th = pi / 5
check("36 deg = pi/5; 11 x pi/5 = 6.9115 vs 3 ln 10 = 6.9078",
      abs(11 * th - 6.9115) < 5e-5 and abs(3 * log(10) - 6.9078) < 5e-5)
check("each 36 deg step multiplies r by 10^3.001628 = 1003.76", abs(10 ** (11 * th / log(10)) - 1003.76) < 0.01)
check("step 8 (288 deg) has exponent 24; step 9 (324) 27; step 12 (432) 36",
      all(int(log10(9) + 11 * (k * 36 * pi / 180) / log(10)) == 3 * k for k in (8, 9, 12)))

# 10. Nested readings
check("1+2+...+11 = 66 = 3 x 19 + 9", sum(range(1, 12)) == 66 == 3 * 19 + 9)
check("leaders 1, 2, 5 add to 8 = 2^3; with 3 they add to 11", 1 + 2 + 5 == 8 == 2 ** 3 and 1 + 2 + 5 + 3 == 11)
check("only four different positive numbers adding to 11 are 1, 2, 3, 5",
      [c for c in itertools.combinations(range(1, 12), 4) if sum(c) == 11] == [(1, 2, 3, 5)])
check("36 = 6^2, 216 = 6^3 = 8 x 27, 24 = 3 x 8", 36 == 6**2 and 216 == 6**3 == 8 * 27 and 24 == 3 * 8)

# 11. The five lines of T (code A) : lines 15..19
check("ALM = 40 + 4 + 0 = 44; YS = 14 + 7 = 21; 29 + 36 = 65 = 44 + 21; 130 / 5 = 26",
      40 + 4 + 0 == 44 and 14 + 7 == 21 and 29 + 36 == 65 == 44 + 21 and (65 + 65) // 5 == 26)

# 12. Normalisations
vol_s3 = 2 * pi ** 2
check("24 pi^2 = 12 x vol(S3), 8 pi^2 = 4 x vol(S3), 4 pi^2 = 2 x vol(S3), with vol(S3) = 2 pi^2",
      all(abs(a * pi ** 2 - b * vol_s3) < 1e-9 for a, b in ((24, 12), (8, 4), (4, 2))))
check("12 = 24/2", 12 == 24 // 2)

# 13. Numerical integration: degree of the identity map S3 -> SU(2) and Chern-Simons
try:
    import numpy as np
    s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
    I2 = np.eye(2, dtype=complex)
    def g(c, t, p):
        x = np.array([np.sin(c)*np.sin(t)*np.cos(p), np.sin(c)*np.sin(t)*np.sin(p), np.sin(c)*np.cos(t)])
        return np.cos(c) * I2 + 1j * sum(x[k] * s[k] for k in range(3))
    def A(c, t, p, h=1e-5):
        G = g(c, t, p); Gi = np.linalg.inv(G)
        d = [(g(c+h, t, p) - g(c-h, t, p)) / (2*h), (g(c, t+h, p) - g(c, t-h, p)) / (2*h), (g(c, t, p+h) - g(c, t, p-h)) / (2*h)]
        return [Gi @ x for x in d]
    N = 24
    cs = (np.arange(N) + .5) * np.pi / N; ts = cs.copy(); ps = (np.arange(2*N) + .5) * 2*np.pi / (2*N)
    dv = (np.pi/N) * (np.pi/N) * (2*np.pi/(2*N)); deg = 0
    for c in cs:
        for t in ts:
            for p in ps:
                a = A(c, t, p)
                deg += 3 * np.trace(a[0] @ (a[1] @ a[2] - a[2] @ a[1])) * dv
    deg = (deg / (24 * np.pi ** 2)).real
    check("degree of the identity map = (1/24pi^2) int Tr(g^-1 dg)^3 = 1 (numerical)", abs(deg - 1) < 0.01, "got %.4f" % deg)
except ImportError:
    print("SKIP  numerical check (numpy not installed)")

print("\nFAILED: %d" % fails if fails else "\nAll checks passed.")
