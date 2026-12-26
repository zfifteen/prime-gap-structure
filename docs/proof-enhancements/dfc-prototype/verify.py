"""Divisor-field certificate verifier. Python standard library only.

Verifies a certificate asserting the Gap Winner Rule on one prime gap:

    p and q are consecutive primes, and within the open interval (p, q)
    the minimum divisor count is d, first attained at w.

SOUNDNESS MODEL. The verifier trusts nothing in the certificate. Every
numeric claim is either recomputed or checked against a supplied witness.
The only inputs taken on faith are the integers p, q, w and d, which are
the statement being proved, not evidence for it.

The verifier never factors anything hard. It performs trial division by
small primes it sieves itself, modular exponentiations, and integer square
roots. Where those are not enough to reach the required bound, the
certificate must supply an explicit factorization, which the verifier
checks by multiplication plus recursive Pratt certificates.

Usage:  python3 verify.py certificate.json
Exit code 0 on accept, 1 on reject.
"""

import json
import sys
from math import gcd, isqrt

FERMAT_BASES = (2, 3, 5, 7, 11, 13)
MAX_SMOOTH_BOUND = 10 ** 6


# ---------------------------------------------------------------- utilities

def sieve(limit):
    """Primes up to limit, computed here and not taken from the certificate."""
    flags = bytearray([1]) * (limit + 1)
    flags[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if flags[i]:
            flags[i * i::i] = bytearray(len(flags[i * i::i]))
    return [i for i in range(limit + 1) if flags[i]]


def is_perfect_square(n):
    r = isqrt(n)
    return r * r == n, r


class Reject(Exception):
    pass


def require(cond, msg):
    if not cond:
        raise Reject(msg)


def strict_int(x, what):
    """Parse an integer from the certificate without silent coercion.

    A plain int(x) accepts a JSON float and truncates it, and accepts a JSON
    boolean as 0 or 1, because bool is a subclass of int in Python. Either
    creates a parser differential: this verifier would check one value while
    a downstream reader of the same JSON sees another. Only a true integer
    or a base ten digit string is accepted here. Reported by Gemini,
    2026-12-26.
    """
    if isinstance(x, bool):
        raise Reject("%s is a boolean, not an integer" % what)
    if type(x) is int:
        return x
    if isinstance(x, str):
        body = x[1:] if x[:1] == "-" else x
        if body.isdigit() and body == body.lstrip("0") or body == "0":
            return int(x)
        raise Reject("%s is not a base ten integer string: %r" % (what, x))
    raise Reject("%s has type %s, which is not an integer"
                 % (what, type(x).__name__))


# ------------------------------------------------------------ primality

def pratt_verify(n, certs, depth=0):
    """Verify n is prime from a Pratt certificate tree.

    certs maps str(n) -> {"base": a, "factors": [[r, e], ...]} where the r
    are the distinct primes of n - 1. Correctness: if a^(n-1) = 1 mod n and
    a^((n-1)/r) != 1 mod n for every prime r dividing n - 1, then the order
    of a is exactly n - 1, so the group of units has n - 1 elements and n
    is prime. Each r is proved prime by the same rule, recursively, down to
    leaves below SMALL_PRIME_LEAF which are checked by trial division.
    """
    require(depth < 64, "pratt recursion too deep at %d" % n)
    if n < 2:
        return False
    if n < 1 << 20:
        if n < 2:
            return False
        for i in range(2, isqrt(n) + 1):
            if n % i == 0:
                return False
        return True

    entry = certs.get(str(n))
    require(entry is not None, "no primality certificate for %d" % n)
    a = strict_int(entry["base"], "pratt base for %d" % n)
    factors = [(strict_int(r, "pratt factor of %d - 1" % n),
                strict_int(e, "pratt exponent of %d - 1" % n))
               for r, e in entry["factors"]]

    # Exponents must be positive integers. A negative exponent makes r ** e a
    # float, which silently turns the product below into floating point and
    # lets a forged factor list compare equal to n - 1 whenever n - 1 happens
    # to be exactly representable. Reported by Gemini, 2026-12-26.
    prod = 1
    seen = set()
    for r, e in factors:
        require(e >= 1, "pratt exponent %d for factor %d of %d - 1 is not "
                        "a positive integer" % (e, r, n))
        require(r > 1, "pratt factor %d of %d - 1 is not above 1" % (r, n))
        require(r not in seen,
                "pratt factor %d of %d - 1 is listed twice" % (r, n))
        seen.add(r)
        prod *= r ** e
    require(isinstance(prod, int), "pratt product for %d left integer arithmetic" % n)
    require(prod == n - 1,
            "pratt factors of %d - 1 multiply to %d, not %d" % (n, prod, n - 1))

    require(pow(a, n - 1, n) == 1,
            "pratt base %d is not a Fermat unit mod %d" % (a, n))
    for r, _e in factors:
        require(pow(a, (n - 1) // r, n) != 1,
                "pratt base %d has order dividing (n-1)/%d mod %d" % (a, r, n))
        require(pratt_verify(r, certs, depth + 1),
                "pratt subfactor %d of %d - 1 is not prime" % (r, n))
    return True


def fermat_composite(n):
    """True only when n is certainly composite. Never guesses the other way."""
    for a in FERMAT_BASES:
        if a % n == 0:
            continue
        if pow(a, n - 1, n) != 1:
            return True
    return False


# -------------------------------------------------- divisor count machinery

def smooth_split(n, primes):
    """Split n into its primes-smooth part and the remaining cofactor.

    Returns (tau_smooth, cofactor). tau_smooth is the exact divisor count of
    the smooth part, computed from the exponents found by trial division.
    """
    tau_s = 1
    m = n
    for p in primes:
        if m == 1:
            break
        if p * p > m:
            break
        if m % p == 0:
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            tau_s *= e + 1
    return tau_s, m


def cofactor_tau_lower(m):
    """A proved lower bound on tau(m), using no factorization of m at all.

    1  when m == 1
    4  when m is composite and is not a perfect square
    3  when m is a perfect square above 1
    2  otherwise, that is for any m > 1

    The value 4 rests on the elementary fact that tau(x) = 3 holds exactly
    when x is the square of a prime. A composite that is not a perfect
    square is therefore not of that form and has at least four divisors.
    The value 3 holds for any perfect square r^2 with r > 1, whose divisors
    include 1, r and r^2. The fallback 2 holds for every integer above 1
    and needs no evidence whatever.

    Nothing here needs a primality certificate. A lower bound never
    requires knowing that the cofactor is prime, only that it exceeds 1,
    which is the reason this function takes no certificate argument.
    """
    if m == 1:
        return 1, "unit"
    square, root = is_perfect_square(m)
    if square and root > 1:
        return 3, "perfect square"
    if fermat_composite(m):
        return 4, "composite, not a perfect square"
    return 2, "exceeds 1"


def coprime_tau_lower(n, entry):
    """A proved lower bound on tau(n) from a coprime decomposition.

    The certificate supplies n = prod b_i^e_i with every b_i above 1 and the
    b_i pairwise coprime. Then tau(n) >= prod (e_i + 1), because the
    products of chosen powers of distinct coprime parts are distinct
    divisors of n. No b_i has to be prime, so this needs no primality
    certificate, only gcd checks the verifier runs itself.
    """
    parts = [(strict_int(b, "decomposition part of %d" % n),
              strict_int(e, "decomposition exponent of %d" % n))
             for b, e in entry["factorization"]]
    prod = 1
    bound = 1
    for idx, (b, e) in enumerate(parts):
        require(b > 1, "part %d of %d is not above 1" % (b, n))
        require(e >= 1, "part %d of %d has a nonpositive exponent" % (b, n))
        for b2, _e2 in parts[idx + 1:]:
            require(gcd(b, b2) == 1,
                    "parts %d and %d of %d share a factor" % (b, b2, n))
        prod *= b ** e
        bound *= e + 1
    require(isinstance(prod, int),
            "the product for %d left integer arithmetic" % n)
    require(prod == n,
            "the decomposition of %d multiplies to %d" % (n, prod))
    return bound


def exhibited_tau_exact(n, entry, certs):
    """Exact tau(n). Needs every part proved prime, so it costs Pratt trees.

    Used only where the claim is an equality, which in this format is the
    winner alone.
    """
    factors = [(strict_int(b, "exhibited factor of %d" % n),
                strict_int(e, "exhibited exponent of %d" % n))
               for b, e in entry["factorization"]]
    prod = 1
    tau = 1
    seen = set()
    for b, e in factors:
        require(b > 1, "exhibited factor %d of %d is not above 1" % (b, n))
        # Same float coercion hazard as in pratt_verify, and a negative
        # exponent also corrupts the running tau through e + 1.
        require(e >= 1, "exhibited exponent %d for factor %d of %d is not "
                        "a positive integer" % (e, b, n))
        require(b not in seen, "exhibited factor %d of %d repeats" % (b, n))
        seen.add(b)
        require(pratt_verify(b, certs),
                "exhibited factor %d of %d is not proved prime" % (b, n))
        prod *= b ** e
        tau *= e + 1
    require(isinstance(prod, int),
            "exhibited product for %d left integer arithmetic" % n)
    require(prod == n,
            "exhibited factorization of %d multiplies to %d" % (n, prod))
    return tau


# ------------------------------------------------------------------ main

def verify(cert):
    claim = cert["claim"]
    p = strict_int(claim["p"], "claim p")
    q = strict_int(claim["q"], "claim q")
    w = strict_int(claim["w"], "claim w")
    d = strict_int(claim["d"], "claim d")
    certs = cert["primality"]
    rows = cert.get("rows", {})
    bound = strict_int(cert["smooth_bound"], "smooth bound")

    # An unvalidated bound is a denial of service: a negative value crashes
    # isqrt and a huge one exhausts memory in sieve. Reported by Gemini.
    require(2 <= bound <= MAX_SMOOTH_BOUND,
            "smooth bound %d is outside the permitted range 2 to %d"
            % (bound, MAX_SMOOTH_BOUND))

    require(p < w < q, "w is outside the open interval")
    require(q > p + 1, "the interval is empty")

    primes = sieve(bound)

    report = {"cheap": 0, "exhibited": 0, "checked": 0}

    # 1. endpoints
    require(pratt_verify(p, certs), "left endpoint p is not proved prime")
    require(pratt_verify(q, certs), "right endpoint q is not proved prime")

    # 2. the winner, exact divisor count
    wentry = rows.get(str(w - p))
    require(wentry is not None and "factorization" in wentry,
            "the winner needs an exhibited factorization")
    tau_w = exhibited_tau_exact(w, wentry, certs)
    require(tau_w == d, "tau(w) is %d, the claim says %d" % (tau_w, d))

    # 3. every other interior row
    for i in range(1, q - p):
        if p + i == w:
            continue
        n = p + i
        need = d + 1 if n < w else d
        report["checked"] += 1

        tau_s, m = smooth_split(n, primes)
        lower, _why = cofactor_tau_lower(m)
        cheap_bound = tau_s * lower

        if cheap_bound >= need:
            report["cheap"] += 1
            continue

        entry = rows.get(str(i))
        require(entry is not None and "factorization" in entry,
                "row at offset %d needs tau >= %d, the cheap bound gives %d, "
                "and no decomposition was supplied" % (i, need, cheap_bound))
        tau_n = coprime_tau_lower(n, entry)
        require(tau_n >= need,
                "row at offset %d is bounded below by tau %d, under the "
                "required %d" % (i, tau_n, need))
        report["exhibited"] += 1

    # 4. consecutiveness. Every interior row was shown to have tau >= 3,
    #    since need is at least d >= 3 on a composite interval, so no
    #    interior row is prime and q is the next prime after p.
    require(d >= 3, "the claimed interior minimum is below 3")

    return report


def main():
    if len(sys.argv) != 2:
        print("usage: python3 verify.py certificate.json")
        return 2
    with open(sys.argv[1]) as fh:
        cert = json.load(fh)
    try:
        report = verify(cert)
    except Reject as exc:
        print("REJECT: %s" % exc)
        return 1
    c = cert["claim"]
    print("ACCEPT")
    print("  p = %s" % c["p"])
    print("  q = %s  (gap %d)" % (c["q"], int(c["q"]) - int(c["p"])))
    print("  w = %s  (offset %d, tau = %d)"
          % (c["w"], int(c["w"]) - int(c["p"]), int(c["d"])))
    print("  interior rows checked: %d" % report["checked"])
    print("    settled with no factorization: %d" % report["cheap"])
    print("    needing an exhibited factorization: %d" % report["exhibited"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
