import ast
import inspect
import random

import pytest

import problem_09
from problem_09 import heap_sort, heapify, sift_down


def _is_heap(a, n):
    return all(a[(i - 1) // 2] >= a[i] for i in range(1, n))


def test_정렬_함수와_heapq를_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_09))
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            assert False, "import 없이 직접 만드세요 (heapq 금지)"
        if isinstance(node, ast.Call):
            f = node.func
            assert not (isinstance(f, ast.Name) and f.id in ("sorted", "max", "min")), f"{f.id}()를 쓰지 마세요"
            assert not (isinstance(f, ast.Attribute) and f.attr == "sort"), ".sort()를 쓰지 마세요"


def test_아래로_내리기():
    a = [1, 9, 8, 3, 4, 5]
    assert sift_down(a, 0, 6) is None
    assert a == [9, 4, 8, 3, 1, 5]

    a = [1, 9, 8, 3, 4, 5]
    sift_down(a, 0, 3)
    assert a == [9, 1, 8, 3, 4, 5], "앞쪽 n칸만 힙으로 봅니다. 3번 이후는 자식이 아닙니다"

    a = [2, 7, 7]
    sift_down(a, 0, 3)
    assert a == [7, 2, 7], "두 자식이 같으면 왼쪽과 바꿉니다"

    a = [5, 3, 4]
    sift_down(a, 0, 3)
    assert a == [5, 3, 4], "이미 자식보다 크면 그대로입니다"


def test_힙_만들기():
    a = [5, 3, 8, 1, 2]
    assert heapify(a) is None
    assert a == [8, 3, 5, 1, 2]
    a = [9, 12, 28, 32, 40, 45, 50]
    heapify(a)
    assert a == [50, 40, 45, 32, 12, 9, 28]
    a = []
    heapify(a)
    assert a == []


def test_힙_정렬_예시():
    a = [5, 3, 8, 1, 2]
    same = a
    assert heap_sort(a) is None, "a 자체를 정렬하고 아무것도 돌려주지 않습니다"
    assert a is same
    assert a == [1, 2, 3, 5, 8]
    for a in ([], [1], [2, 1], [3, 3, 3], [1, 2, 3, 4], [4, 3, 2, 1]):
        want = sorted(a)
        heap_sort(a)
        assert a == want


def test_무작위():
    rng = random.Random(901)
    for _ in range(300):
        a = [rng.randint(-20, 20) for _ in range(rng.randint(0, 50))]
        b = a[:]
        heapify(b)
        assert _is_heap(b, len(b)), f"heapify 후 힙이 아닙니다: {b}"
        assert sorted(b) == sorted(a), "원소가 바뀌었습니다"
        want = sorted(a)
        heap_sort(a)
        assert a == want


@pytest.mark.timeout(10)
def test_십만_개():
    rng = random.Random(902)
    a = [rng.randint(0, 10**9) for _ in range(100_000)]
    want = sorted(a)
    heap_sort(a)
    assert a == want
