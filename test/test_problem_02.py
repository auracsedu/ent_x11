import random

import pytest

from problem_02 import type_keys, warmer_days


def _ref_warmer(temps):
    n = len(temps)
    out = []
    for i in range(n):
        d = 0
        for j in range(i + 1, n):
            if temps[j] > temps[i]:
                d = j - i
                break
        out.append(d)
    return out


def test_키보드_예시():
    assert type_keys("abc<d") == "abd"
    assert type_keys("<<ab<<<c") == "c"
    assert type_keys("hello<<<<<") == ""
    assert type_keys("") == ""
    assert type_keys("python") == "python"


def test_키보드_무작위():
    rng = random.Random(201)
    for _ in range(200):
        keys = "".join(rng.choice("ab<") for _ in range(rng.randint(0, 30)))
        out = []
        for ch in keys:
            if ch == "<":
                out = out[:-1]
            else:
                out.append(ch)
        assert type_keys(keys) == "".join(out), keys


@pytest.mark.timeout(10)
def test_키보드_백만_글자():
    keys = "ab<" * 300_000 + "<" * 300_000 + "z"
    assert type_keys(keys) == "z"


def test_기온_예시():
    assert warmer_days([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert warmer_days([30, 30, 30]) == [0, 0, 0], "기온이 같으면 더 따뜻한 날이 아닙니다"
    assert warmer_days([1, 2, 3]) == [1, 1, 0]
    assert warmer_days([]) == []
    assert warmer_days([5]) == [0]


def test_기온_무작위():
    rng = random.Random(202)
    for _ in range(300):
        temps = [rng.randint(-5, 5) for _ in range(rng.randint(0, 40))]
        assert warmer_days(temps) == _ref_warmer(temps), temps


@pytest.mark.timeout(3)
def test_기온_십만_일_계속_내려가다_마지막에_오름():
    n = 100_000
    temps = list(range(n, 0, -1)) + [n + 1]
    ans = warmer_days(temps)
    assert ans[:3] == [n, n - 1, n - 2]
    assert ans[-2:] == [1, 0]
