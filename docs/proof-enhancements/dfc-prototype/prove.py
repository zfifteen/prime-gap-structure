"""Divisor-field certificate prover.

Builds a certificate asserting the Gap Winner Rule on one prime gap, in the
layered format that verify.py checks. Uses SymPy for the factoring the
prover genuinely has to do; the verifier shares none of this code and needs
none of these dependencies.

The prover's job is to supply only what the verifier cannot derive:

  layer 1  smooth structure        nothing. The verifier sieves and trial
                                   divides by itself, so this costs zero
                                   certificate bytes beyond one bound.
  layer 2  cheap divisor bounds    nothing. The verifier gets tau(m) >= 4
                                   from a Fermat witness it finds itself
                                   plus an integer square root.
  layer 3  everything else         an exhibited factorization with Pratt
                                   certificates for each prime factor.

Usage:  python3 prove.py [p] > certificate.json
Default p is the K128 counterexample left endpoint.
"""

import json
import sys

from math import isqrt

from sympy import factorint, nextprime, primerange

DEFAULT_P = 3 * 10 ** 24 + 4527623
SMOOTH_BOUND = 1000
FERMAT_BASES = (2, 3, 5, 7, 11, 13)


def pratt_tree(n, out):
    """Add a Pratt certificate for prime n to out, recursively."""
    if n < 1 << 20 or str(n) in out:
        return
    fac = factorint(n - 1)
    base = None
    for a in range(2, 200):
        if pow(a, n - 1, n) != 1:
            continue
        if all(pow(a, (n - 1) // r, n) != 1 for r in fac):
            base = a
            break
    if base is None:
        raise RuntimeError("no Pratt base found for %d" % n)
    out[str(n)] = {"base": base,
                   "factors": [[str(r), e] for r, e in sorted(fac.items())]}
    for r in fac:
        pratt_tree(r, out)


def fermat_composite(n):
    for a in FERMAT_BASES:
        if a % n == 0:
            continue
        if pow(a, n - 1, n) != 1:
            return True
    return False


def smooth_split(n, primes):
    tau_s = 1
    m = n
    for p in primes:
        if p * p > m and m > 1:
            break
        if m % p == 0:
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            tau_s *= e + 1
    return tau_s, m


def cheap_lower(m):
    """Mirror of the verifier's rule, so the prover knows what it must supply.

    No primality certificate is ever emitted here. A lower bound on tau
    needs only that the cofactor exceeds 1.
    """
    if m == 1:
        return 1
    r = isqrt(m)
    if r > 1 and r * r == m:
        return 3
    if fermat_composite(m):
        return 4
    return 2


def build(p):
    q = nextprime(p)
    gap = q - p
    if gap < 2:
        raise SystemExit("the gap after %d is empty" % p)

    full = {i: factorint(p + i) for i in range(1, gap)}
    taus = {i: _tau(f) for i, f in full.items()}

    d = min(taus.values())
    offset_w = min(i for i in taus if taus[i] == d)
    w = p + offset_w

    certs = {}
    pratt_tree(p, certs)
    pratt_tree(q, certs)

    primes = list(primerange(2, SMOOTH_BOUND + 1))
    rows = {}

    # the winner always carries an exhibited factorization
    rows[str(offset_w)] = {
        "factorization": [[str(b), e] for b, e in sorted(full[offset_w].items())]}
    for b in full[offset_w]:
        pratt_tree(b, certs)

    cheap = exhibited = 0
    for i in range(1, gap):
        if i == offset_w:
            continue
        n = p + i
        need = d + 1 if n < w else d
        tau_s, m = smooth_split(n, primes)
        lower = cheap_lower(m)
        if tau_s * lower >= need:
            cheap += 1
            continue
        # A lower bound only needs pairwise coprime parts above 1, so the
        # prover emits the prime power parts and no primality certificates.
        rows[str(i)] = {
            "factorization": [[str(b), e] for b, e in sorted(full[i].items())]}
        exhibited += 1

    cert = {
        "format": "pgs-divisor-field-certificate/1",
        "statement": (
            "p and q are consecutive primes; within the open interval (p, q) "
            "the minimum divisor count is d and it is first attained at w"),
        "claim": {"p": str(p), "q": str(q), "w": str(w), "d": d},
        "smooth_bound": SMOOTH_BOUND,
        "primality": certs,
        "rows": rows,
        "prover_summary": {
            "interior_rows": gap - 1,
            "settled_without_factorization": cheap,
            "exhibited_factorizations": exhibited + 1,
        },
    }
    return cert


def _tau(fac):
    t = 1
    for e in fac.values():
        t *= e + 1
    return t


def main():
    p = int(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_P
    json.dump(build(p), sys.stdout, indent=1, sort_keys=True)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
