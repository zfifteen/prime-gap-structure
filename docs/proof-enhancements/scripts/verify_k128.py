#!/usr/bin/env python3
"""Check a counterexample to the proposed universal 128-position window.

Run with Python 3.9 or later. The default proof uses only integer arithmetic
and the standard library. No search, network access or probabilistic test is
needed. It proves that the first minimum occurs at offset 134 in a gap with
no perfect square. This gap satisfies the dynamic cutoff and lies outside
the three finite residual ranges.

    python3 verify_k128.py
    python3 verify_k128.py --base       # also replay the small cutoff table
    python3 verify_k128.py --residual   # also replay three rows, needs SymPy

Sources for the definitions and the *separate* finite tables
https://github.com/zfifteen/prime-gap-structure/blob/ba9f1a5a925129312a7ab33241d4cea764115f4c/PROOF.md#L189-L200
https://github.com/zfifteen/prime-gap-structure/blob/ba9f1a5a925129312a7ab33241d4cea764115f4c/PROOF.md#L552-L588
https://github.com/zfifteen/prime-gap-structure/blob/48e24f54d20d9af33358d1ef9c05ad7446a3a4cb/gwr/findings/prime_gap_admissibility_theorem.md#L119-L162

The old conditional lemma assumes t <= 128. This example refutes only the
claim that every such gap with a four-divisor integer has t <= 128.
"""
import argparse
from array import array
from functools import lru_cache
from math import isqrt, prod

P = 3 * 10**24 + 4_527_623
Q = P + 176
W = P + 134
U, V = 3_342_299, 897_585_763_571_721_143

# Each entry supplies a Lucas witness and the prime factors of n-1
# with multiplicity. All terminal primes are checked by trial division.
LUCAS = {
    29_983: (5, (2, 3, 19, 263)),
    39_161: (3, (2, 2, 2, 5, 11, 89)),
    234_967: (5, (2, 3, 39161)),
    277_793: (3, (2, 2, 2, 2, 2, 8681)),
    473_167: (5, (2, 3, 3, 97, 271)),
    1_409_803: (2, (2, 3, 234967)),
    3_342_299: (2, (2, 541, 3089)),
    3_715_687: (3, (2, 3, 3, 3, 13, 67, 79)),
    13_467_343: (6, (2, 3, 7, 43, 7457)),
    25_001_371: (2, (2, 3, 3, 5, 277793)),
    15_569_086_969: (11, (2, 2, 2, 3, 3, 457, 473167)),
    186_829_043_629: (2, (2, 2, 3, 15569086969)),
    4_110_238_959_839: (11, (2, 11, 186829043629)),
    59_996_709_780_435_641: (3, (2, 2, 2, 5, 79, 1409803, 13467343)),
    150_235_283_477_454_041: (3, (2, 2, 2, 5, 47, 4051, 5309, 3715687)),
    897_585_763_571_721_143: (5, (2, 137, 797, 4110238959839)),
    3_000_000_000_000_000_004_527_623: (5, (2, 25001371, 59996709780435641)),
    3_000_000_000_000_000_004_527_799: (3, (2, 3, 3, 37, 29983, 150235283477454041)),
}

# For offsets 1 to 133, give two distinct nontrivial divisors below sqrt(n).
# Each line contains at most five consecutive offsets, starting at the offset in the comment.
EARLIER = (
    (2, 3), (5, 7), (2, 31), (3, 9), (2, 4),  # 1
    (19, 127), (2, 3), (443, 525531641), (2, 4), (3, 563),  # 6
    (2, 47), (5, 1669), (2, 3), (13, 61), (2, 97),  # 11
    (3, 7), (2, 4), (11, 23), (2, 3), (29, 569),  # 16
    (2, 4), (3, 5), (2, 7), (17, 11159), (2, 3),  # 21
    (535957, 31085111), (2, 5), (3, 1801), (2, 4), (7, 4787),  # 26
    (2, 3), (5, 1523), (2, 4), (3, 31), (2, 53),  # 31
    (377327, 13794727), (2, 3), (113, 1163189), (2, 283), (3, 9),  # 36
    (2, 4), (5, 151), (2, 3), (7, 19), (2, 4),  # 41
    (3, 83), (2, 5), (2141, 50497), (2, 3), (101918767, 151970473),  # 46
    (2, 7), (3, 5), (2, 4), (139, 293), (2, 3),  # 51
    (421, 248089), (2, 4), (3, 7), (2, 283022263), (41, 59),  # 56
    (2, 3), (5, 11), (2, 19), (3, 23), (2, 4),  # 61
    (13, 809), (2, 3), (131, 2168921), (2, 4), (3, 79),  # 66
    (2, 2879), (5, 7), (2, 3), (7603, 1369651), (2, 17),  # 71
    (3, 9), (2, 4), (29, 28057), (2, 3), (2137, 60647591),  # 76
    (2, 4), (3, 5), (2, 1873021), (11, 281), (2, 3),  # 81
    (7, 49), (2, 5), (3, 53), (2, 4), (107, 2969),  # 86
    (2, 3), (5, 13), (2, 4), (3, 9), (2, 11),  # 91
    (31, 5226101), (2, 3), (10949, 2678549), (2, 74775833479), (3, 7),  # 96
    (2, 4), (5, 25), (2, 3), (11299, 1786277), (2, 4),  # 101
    (3, 11), (2, 5), (1229, 4869659), (2, 3), (23, 395189),  # 106
    (2, 2269441), (3, 5), (2, 4), (7, 26203), (2, 3),  # 111
    (211, 743), (2, 4), (3, 13), (2, 59), (19, 547),  # 116
    (2, 3), (5, 937), (2, 1297), (3, 1595369), (2, 4),  # 121
    (17, 73), (2, 3), (7, 11), (2, 4), (3, 9),  # 126
    (2, 13), (5, 63021858143), (2, 3),  # 131
)

# One proper divisor for each of the 41 offsets 135 to 175.
LATER = (
    2, 3, 2, 37, 2, 71, 2, 3, 2, 13, 2, 10148715407, 2, 3, 2, 11, 2, 5, 2, 3,
    2, 7, 2, 19, 2, 3, 2, 5, 2, 521, 2, 3, 2, 103, 2, 7, 2, 3, 2, 7867, 2,
)


def require(condition, context):
    if not condition:
        raise ValueError(f"Certificate failed at {context}")


@lru_cache(None)
def prove_prime(n):
    require(n >= 2, n)
    if n <= 10_000:
        require(all(n % d for d in range(2, isqrt(n) + 1)), n)
        return
    a, factors = LUCAS[n]
    require(prod(factors) == n - 1 and all(2 <= r < n for r in factors), n)
    require(pow(a, n - 1, n) == 1, n)
    for r in set(factors):
        prove_prime(r)
        require(pow(a, (n - 1) // r, n) != 1, (n, r))
    # The order of a modulo n divides n-1 and cannot divide (n-1)/r
    # for any prime r dividing n-1. It equals n-1, so n is prime.


def check_example():
    for n in (P, Q, U, V):
        prove_prime(n)
    require(P < W < Q and W - P > 128, W)
    require(U < V and U * V == W, W)  # exactly four divisors
    require(isqrt(P) == isqrt(Q), 'square exclusion')
    require(len(EARLIER) == W - P - 1 and len(LATER) == Q - W - 1, 'coverage')
    for n, (a, b) in enumerate(EARLIER, P + 1):
        require(1 < a < b and b*b < n and n % a == n % b == 0, n)
        # 1, a, b, n/b, n/a, n are six distinct divisors.
    for n, a in enumerate(LATER, W + 1):
        require(1 < a and a*a < n and n % a == 0, n)
        # 1, a, n/a, n are four distinct divisors.
    print(f'Consecutive primes  p = {P}, q = {Q}, gap = {Q-P}')
    print(f'No squares. All {len(EARLIER)} earlier counts >= 6. All {len(LATER)} later counts >= 4.')
    print(f'First minimum  w = {W} = {U} * {V}, tau(w) = 4, offset = {W-P} > 128')


def check_base():
    # Count unordered divisor pairs, once for a square root and twice otherwise.
    limit = 8_886_111
    tau = array('H', [0]) * limit
    for a in range(1, isqrt(limit - 1) + 1):
        tau[a*a] += 1
        for n in range(a*a + a, limit, a):
            tau[n] += 2
    count = twins = largest = largest4 = 0
    p = 3
    for q in range(5, limit, 2):
        if tau[q] != 2:
            continue
        count += 1
        twins += q == p + 2
        w = p + 1
        for n in range(p + 2, q):
            if tau[n] < tau[w]:
                w = n
        largest = max(largest, w - p)
        if tau[w] == 4:
            largest4 = max(largest4, w - p)
        p = q
    result = count, twins, count - twins, largest, largest4
    require(result == (595339, 53258, 542081, 60, 30), result)
    print(f'Below {limit}  nonempty = {count}, twins = {twins}, longer = {count-twins}')
    print(f'Maximum offset = {largest}, maximum with minimum 4 = {largest4}')


def check_residual():
    try:
        from sympy import divisor_count, integer_nthroot, nextprime, prevprime, primerange
    except ImportError as error:
        raise SystemExit('Only --residual needs SymPy. Install with python3 -m pip install sympy.') from error

    # For each D here, D is a product of two distinct primes. The only
    # possibilities for tau(n)=D are r**(D-1) and r**a * s**b, r != s.
    # Bertrand gives n < 2*p <= 2**(D-1). Include equality, then filter.
    specs = [(35, 6, 4, (5, 5, 0, 12, 0)),
             (39, 12, 2, (655, 623, 32, 38, 109)),
             (55, 10, 4, (439, 412, 27, 36, 80))]
    for d, a, b, expected in specs:
        high = 2**(d - 2)
        ceiling = 2*high

        def prime_roots(limit, exponent):
            return primerange(2, int(integer_nthroot(limit, exponent)[0]) + 1)

        values = {r**(d - 1) for r in prime_roots(ceiling, d - 1)}
        for r in prime_roots(ceiling // 2**b, a):
            for s in prime_roots(ceiling // r**a, b):
                if r != s:
                    values.add(r**a * s**b)
        total = eliminated = exceptions = maximum = later = 0
        for n in sorted(values):
            if n <= 5_000_000_000:
                continue
            p = int(prevprime(n))
            if not 5_000_000_000 < p <= high:
                continue
            q = int(nextprime(n))
            counts = [int(divisor_count(i)) for i in range(p + 1, q)]
            require(counts[n - p - 1] == d, (d, n))
            total += 1
            minimum = min(counts)
            t = 1 + counts.index(minimum)
            require(p + t != n, ('residual winner', n))
            if minimum == 4:
                maximum = max(maximum, t)
            if minimum == 4 and t <= 128:
                eliminated += 1
                later += p + t > n
            else:
                exceptions += 1
        result = total, eliminated, exceptions, maximum, later
        require(result == expected, (d, result))
        print(f'tau = {d}  total = {total}, eliminated = {eliminated}, exceptions = {exceptions}, '
              f'max first 4 = {maximum}, first 4 after candidate = {later}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Verify the fixed-window counterexample.')
    parser.add_argument('--base', action='store_true', help='also check all small nonempty gaps')
    parser.add_argument('--residual', action='store_true', help='also check finite residual rows with SymPy')
    args = parser.parse_args()
    check_example()
    if args.base:
        check_base()
    if args.residual:
        check_residual()
