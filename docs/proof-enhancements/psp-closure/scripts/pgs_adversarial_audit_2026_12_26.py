"""PGS adversarial research, December 26, 2026.

Near root divisor band: measured scale on prime square blocks.

STATE SEPARATION. This script produces a measured result on an exactly stated
regime. It proves nothing, it promotes nothing, and it changes no canonical
status. PROOF.md controls theorem status. The divisor band of the December 25
note is research tier under its own status table, not a PROOF.md theorem, and
Prime-Square Proximity and universal bounded compression remain open.

CLASSICAL METHOD ROLE. Factorization and primality calls below run in the
downstream audit role only, at explicit user request for this comparison. They
do not generate primes, do not choose an endpoint, and carry no PGS inference.
They are confined to this file and are physically separate from generator and
inference paths.

OBJECT UNDER MEASUREMENT. Take a prime root r. Walk backward from r squared in
even steps and factor each row. For each row ask how far the nearest proper
divisor sits from r. The December 25 note states that those divisors either hug
the root or sit far from it, with an empty region between. This script measures
where the near edge of that empty region actually falls.

Formally: the dynamic cutoff is C(r^2) = max(64, ceil(ln(r^2)^2 / 2)) and the
rows are x_m = r^2 - 2m for 1 <= m <= M with M = C // 2. For a proper divisor a
with 1 < a < r write h = r - a. The pair is symmetric exactly when h^2 = 2m.
This script reports the smallest nonsymmetric h per root.

TWO BOUNDS COMPARED.

  elementary floor    h >= sqrt(r / 2)
      From the exact identity h^2 = d(r - h) + 2m with d >= 1 and h <= r / 2.
      Holds for every root with no density hypothesis. Contributed by Gemini
      during the December 26 cross model audit.

  December 25 band    h >> r / (ln r)^(3 + delta)
      The density one statement of Lemma A and Lemma B. Two features of that
      statement matter for reading the table below. The implied constant is
      unspecified, so a measured ratio h (ln r)^3 / r below 1 is consistent
      with it. The statement also permits a density zero exceptional set of
      roots. This script therefore reports the ratio and does not label any
      root a counterexample.

The two cross at r near 8.1e6. Below the crossover the elementary floor is the
stronger statement, so the December 25 band is testable only above it. Every
root sampled here sits above the crossover.

REGIME. Prime roots in the decades 1e7, 1e8, 1e9 and 1e10, fifteen consecutive
roots from each decade, sixty roots in all. Row magnitudes run to 1e20. No
claim of verified or validated status attaches to this run and none of the
program level evidence surface language applies to it.

Dependency: SymPy, as used by the residual enumeration named in PROOF.md.
Run from the repository root.
"""

from math import ceil, log, sqrt
from statistics import median

from sympy import factorint, nextprime

DECADES = (10 ** 7, 10 ** 8, 10 ** 9, 10 ** 10)
ROOTS_PER_DECADE = 15
EXPONENTS = (2.0, 2.5, 3.0, 3.5, 4.0)
CROSSOVER = 8.1e6


def cutoff(n):
    """Dynamic cutoff C(n) of the placement conjectures."""
    return max(64, ceil(log(n) ** 2 / 2))


def divisors_from(fac):
    out = [1]
    for base, exp in fac.items():
        out = [d * base ** k for d in out for k in range(exp + 1)]
    return out


def smallest_nonsymmetric_h(r):
    """Smallest h = r - a over nonsymmetric proper divisors a < r in the block.

    Returns (rows, h, prime_rows). h is None when no row carries such a divisor.
    """
    rows = cutoff(r * r) // 2
    best = None
    prime_rows = 0
    for m in range(1, rows + 1):
        n = r * r - 2 * m
        fac = factorint(n)
        if len(fac) == 1 and next(iter(fac.values())) == 1:
            prime_rows += 1
            continue
        for a in divisors_from(fac):
            if a <= 1 or a >= r:
                continue
            h = r - a
            if h * h == 2 * m:
                continue
            if best is None or h < best:
                best = h
    return rows, best, prime_rows


def main():
    print("PGS adversarial audit 2026-12-26")
    print("near root divisor band, measured scale")
    print("source commit ca63e98384cfeb820158845f76efa895a7e2ce5c")
    print()
    print("Measured result on the stated regime. No theorem status changes.")
    print("Classical factorization runs in the downstream audit role only.")
    print("Bound crossover at r near %.1e; every root below is above it." % CROSSOVER)
    print()

    header = "%13s %6s %13s %12s %14s %10s" % (
        "r", "rows", "min h", "sqrt(r/2)", "r/(ln r)^3", "ratio")
    print(header)
    print("-" * len(header))

    per_decade = {}
    all_ratios = []
    sub_unit = 0
    below_crossover = 0
    for base in DECADES:
        ratios = []
        shown = 0
        r = base
        for _ in range(ROOTS_PER_DECADE):
            r = nextprime(r)
            if r <= CROSSOVER:
                below_crossover += 1
            rows, h, _prime_rows = smallest_nonsymmetric_h(r)
            if h is None:
                continue
            ratios.append(h / r)
            ratio = h * log(r) ** 3 / r
            all_ratios.append((ratio, r, h))
            if ratio < 1.0:
                sub_unit += 1
            if shown < 2 or ratio < 1.0:
                print("%13d %6d %13d %12.0f %14.0f %10.2f" % (
                    r, rows, h, sqrt(r / 2), r / log(r) ** 3, ratio))
                shown += 1
        per_decade[base] = ratios

    total = sum(len(v) for v in per_decade.values())
    worst = min(all_ratios)
    print()
    print("roots measured: %d   roots below crossover: %d" % (total, below_crossover))
    print("ratio h (ln r)^3 / r:  smallest %.2f at r = %d (h = %d)"
          % (worst[0], worst[1], worst[2]))
    print("roots with ratio below 1: %d of %d" % (sub_unit, total))
    print("A ratio below 1 is consistent with the December 25 statement, whose")
    print("implied constant is unspecified and which permits a density zero")
    print("exceptional set. No root here is a counterexample to it.")
    print("Two roots shown per decade; every sub unit ratio is also shown.")
    print()

    print("SHAPE FIT. If the band scales as r / (ln r)^c then the quantity")
    print("median(h / r) * (ln r)^c is flat across decades. The flattest")
    print("exponent is the measured scale.")
    print()
    head2 = "%9s %9s %11s %11s %11s %11s" % (
        "exponent", "drift", "1e7", "1e8", "1e9", "1e10")
    print(head2)
    print("-" * len(head2))
    best_c = None
    best_drift = None
    for c in EXPONENTS:
        cols = [median(per_decade[b]) * log(nextprime(b)) ** c for b in DECADES]
        drift = (cols[-1] / cols[0] - 1) * 100
        if best_drift is None or abs(drift) < abs(best_drift):
            best_drift = drift
            best_c = c
        print("%9.1f %8.0f%% %11.2f %11.2f %11.2f %11.2f" % (
            c, drift, cols[0], cols[1], cols[2], cols[3]))

    print()
    print("flattest sampled exponent: %.1f at %+.0f%% drift across the regime"
          % (best_c, best_drift))
    print("median constant at exponent 3.0: %.1f"
          % median([median(per_decade[b]) * log(nextprime(b)) ** 3.0
                    for b in DECADES]))
    print()
    print("Sixty roots is a probe, not a determination of the constant.")
    print("Unresolved: the exponent between 2.5 and 3.0, and every root")
    print("outside the sampled decades.")


if __name__ == "__main__":
    main()
