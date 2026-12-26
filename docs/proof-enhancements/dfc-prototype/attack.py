"""Tamper suite. Each case corrupts a valid certificate in one specific way
and asserts that verify.py rejects it. A verifier that accepts any of these
is unsound. Standard library only.

Usage: python3 attack.py certificate.json
"""

import copy
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verify


def run(cert):
    try:
        verify.verify(cert)
        return None
    except verify.Reject as exc:
        return str(exc)
    except Exception as exc:  # any crash is also a failure to accept
        return "crash: %r" % exc


def main():
    base = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "certificate.json"))

    assert run(base) is None, "the untampered certificate must verify"
    print("control: untampered certificate ACCEPTS as expected")
    print()

    cases = []

    def case(name, mutate):
        c = copy.deepcopy(base)
        mutate(c)
        cases.append((name, c))

    p = int(base["claim"]["p"])
    w = int(base["claim"]["w"])

    def shift_winner(c):
        c["claim"]["w"] = str(w + 2)
    case("winner moved to a different interior row", shift_winner)

    def wrong_d(c):
        c["claim"]["d"] = 3
    case("claimed interior minimum lowered to 3", wrong_d)

    def wrong_d_high(c):
        c["claim"]["d"] = 6
    case("claimed interior minimum raised to 6", wrong_d_high)

    def drop_row(c):
        k = sorted(k for k in c["rows"] if k != str(w - p))[0]
        del c["rows"][k]
    case("a required exhibited decomposition deleted", drop_row)

    def bad_product(c):
        k = sorted(k for k in c["rows"] if k != str(w - p))[0]
        b, e = c["rows"][k]["factorization"][0]
        c["rows"][k]["factorization"][0] = [str(int(b) + 2), e]
    case("an exhibited decomposition no longer multiplies to the row", bad_product)

    def non_coprime(c):
        # inflate the bound by splitting a part into two copies that share a factor
        k = sorted(k for k in c["rows"] if k != str(w - p))[0]
        f = c["rows"][k]["factorization"]
        if f and int(f[0][1]) >= 2:
            b, e = f[0]
            f[0] = [b, 1]
            f.append([b, int(e) - 1])
        else:
            f.append(list(f[0]))
    case("parts made non coprime to inflate the bound", non_coprime)

    def composite_endpoint(c):
        c["claim"]["p"] = str(p + 1)
    case("left endpoint replaced by a composite", composite_endpoint)

    def bad_pratt_base(c):
        k = next(iter(c["primality"]))
        c["primality"][k]["base"] = 1
    case("a Pratt base replaced by 1", bad_pratt_base)

    def bad_pratt_factors(c):
        k = str(p)
        if k in c["primality"]:
            c["primality"][k]["factors"] = [["2", 1]]
    case("Pratt factor list for p truncated", bad_pratt_factors)

    def winner_not_prime_parts(c):
        # claim the winner factors into a composite times something
        c["rows"][str(w - p)]["factorization"] = [[str(w // 3), 1], ["3", 1]]
    case("winner decomposed with a composite part", winner_not_prime_parts)

    def shrink_smooth_bound(c):
        c["smooth_bound"] = 2
    case("smooth bound reduced to 2", shrink_smooth_bound)

    width = max(len(n) for n, _ in cases)
    failures = 0
    for name, c in cases:
        msg = run(c)
        ok = msg is not None
        if not ok:
            failures += 1
        print("%-*s  %s" % (width, name, "REJECTED" if ok else "*** ACCEPTED ***"))
        if ok:
            print("%s    reason: %s" % (" " * width, msg[:96]))

    print()
    if failures:
        print("UNSOUND: %d tampered certificate(s) were accepted" % failures)
        return 1
    print("all %d tampered certificates rejected" % len(cases))
    return 0


if __name__ == "__main__":
    sys.exit(main())
