"""Small, offline regression checks for the arithmetic proofs."""
import importlib.util
import math
from pathlib import Path

import pytest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "verify_k128.py"


@pytest.fixture
def checker():
    spec = importlib.util.spec_from_file_location("verify_k128", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_example(checker):
    checker.check_example()
    assert checker.W - checker.P == 134
    assert checker.Q - checker.P == 176
    assert math.ceil(math.log(checker.Q) ** 2 / 2) == 1589


@pytest.mark.parametrize("part", ["prefix", "suffix", "divisor", "factor", "lucas"])
def test_corruption_rejected(checker, part):
    if part == "prefix":
        checker.EARLIER = checker.EARLIER[:-1]
    elif part == "suffix":
        checker.LATER = checker.LATER[:-1]
    elif part == "divisor":
        checker.EARLIER = ((2, 2),) + checker.EARLIER[1:]
    elif part == "factor":
        checker.U = 3
    else:
        checker.LUCAS[checker.P] = (1, checker.LUCAS[checker.P][1])
    with pytest.raises(ValueError):
        checker.check_example()


def test_interval_margin():
    # Every possible earlier pair (k,w) below 729 with w first to attain d.
    # Compare the scores exactly, then also check the quantitative margin.
    counts = [0] * 729
    for divisor in range(1, len(counts)):
        for n in range(divisor, len(counts), divisor):
            counts[n] += 1
    pairs = 0
    for w in range(4, len(counts)):
        d = counts[w]
        if d < 3:
            continue
        for k in range(w - 1, 3, -1):
            e = counts[k]
            if e <= d:
                break
            assert w < 2 * k
            assert k ** (e - 2) > w ** (d - 2)
            margin = (e - 2) * math.log(k) - (d - 2) * math.log(w)
            assert margin > (1 - math.log(2)) * math.log(w / 4)
            pairs += 1
    assert pairs == 283
