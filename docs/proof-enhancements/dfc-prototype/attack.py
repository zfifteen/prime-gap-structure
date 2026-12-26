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

    # Cases below were added after Gemini's audit of 2026-12-26, which found
    # that an unvalidated exponent field lets r ** e become a float and the
    # product comparison leave exact integer arithmetic.

    def negative_exponent_exhibited(c):
        f = c["rows"][str(w - p)]["factorization"]
        c["rows"][str(w - p)]["factorization"] = [
            [f[0][0], 1], [f[1][0], 1], ["3", -1], ["5", -1]]
    case("negative exponents in the winner decomposition", negative_exponent_exhibited)

    def negative_exponent_pratt(c):
        k = str(p)
        if k in c["primality"]:
            fs = c["primality"][k]["factors"]
            c["primality"][k]["factors"] = fs + [["3", -1]]
    case("negative exponent in a Pratt factor list", negative_exponent_pratt)

    def zero_exponent_exhibited(c):
        f = c["rows"][str(w - p)]["factorization"]
        c["rows"][str(w - p)]["factorization"] = f + [["3", 0]]
    case("zero exponent padded into the winner decomposition", zero_exponent_exhibited)

    def duplicate_pratt_factor(c):
        k = str(p)
        if k in c["primality"]:
            fs = c["primality"][k]["factors"]
            c["primality"][k]["factors"] = fs + [list(fs[0])]
    case("duplicate factor in a Pratt list", duplicate_pratt_factor)

    def negative_smooth_bound(c):
        c["smooth_bound"] = -1
    case("negative smooth bound", negative_smooth_bound)

    def huge_smooth_bound(c):
        c["smooth_bound"] = 10 ** 10
    case("smooth bound set to 1e10 for memory exhaustion", huge_smooth_bound)

    def float_claim_d(c):
        c["claim"]["d"] = 4.9
    case("claim d supplied as the float 4.9", float_claim_d)

    def bool_claim_d(c):
        c["claim"]["d"] = True
    case("claim d supplied as the boolean true", bool_claim_d)

    def float_exponent_field(c):
        f = c["rows"][str(w - p)]["factorization"]
        c["rows"][str(w - p)]["factorization"] = [[f[0][0], 1.0], [f[1][0], 1]]
    case("an exponent supplied as the float 1.0", float_exponent_field)

    def float_forged_pratt(c):
        # the mechanism Gemini described: a product that only equals n - 1
        # once it has left integer arithmetic
        k = str(p)
        if k in c["primality"]:
            c["primality"][k]["factors"] = [[str(2 ** 61), 1], ["2", -1]]
    case("Pratt list forged to match only in floating point", float_forged_pratt)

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
