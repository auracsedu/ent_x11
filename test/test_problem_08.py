import ast
import inspect
import random

import pytest

import problem_08
from problem_08 import MaxHeap


def _is_heap(a):
    return all(a[(i - 1) // 2] >= a[i] for i in range(1, len(a)))


def test_heapq와_정렬을_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_08))
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            assert False, "import 없이 직접 만드세요 (heapq 금지)"
        if isinstance(node, ast.Call):
            f = node.func
            assert not (isinstance(f, ast.Name) and f.id in ("sorted", "max")), f"{f.id}()를 쓰지 말고 위로 올리기 / 아래로 내리기로 만드세요"
            assert not (isinstance(f, ast.Attribute) and f.attr == "sort"), ".sort()를 쓰지 마세요"


def test_모의고사_예시():
    h = MaxHeap()
    h.a = [50, 32, 45, 12, 28, 40, 9]
    h.push(48)
    assert h.a == [50, 48, 45, 32, 28, 40, 9, 12]
    assert h.pop() == 50
    assert h.a == [48, 32, 45, 12, 28, 40, 9]


def test_교재_예시():
    h = MaxHeap()
    h.a = [20, 15, 19, 4, 13, 11, 17]
    h.push(23)
    assert h.a == [23, 20, 19, 15, 13, 11, 17, 4]
    assert h.pop() == 23
    assert h.a == [20, 15, 19, 4, 13, 11, 17]


def test_꺼내면_큰_순서():
    h = MaxHeap()
    for x in [5, 3, 8, 1, 2]:
        h.push(x)
    assert len(h) == 5
    assert h.peek() == 8
    assert len(h) == 5, "peek은 꺼내지 않습니다"
    assert [h.pop() for _ in range(5)] == [8, 5, 3, 2, 1]
    assert len(h) == 0


def test_빈_힙():
    h = MaxHeap()
    with pytest.raises(IndexError):
        h.pop()
    with pytest.raises(IndexError):
        h.peek()
    h.push(1)
    assert h.pop() == 1
    with pytest.raises(IndexError):
        h.pop()


def test_무작위():
    rng = random.Random(116)
    h = MaxHeap()
    model = []
    for _ in range(2000):
        if model and rng.random() < 0.4:
            m = max(model)
            model.remove(m)
            assert h.pop() == m
        else:
            x = rng.randint(-50, 50)
            h.push(x)
            model.append(x)
        assert _is_heap(h.a), f"힙 규칙이 깨졌습니다: {h.a[:15]} ..."
        assert len(h) == len(model)


@pytest.mark.timeout(10)
def test_십만_개():
    rng = random.Random(117)
    xs = [rng.randint(0, 10**9) for _ in range(100_000)]
    h = MaxHeap()
    for x in xs:
        h.push(x)
    out = [h.pop() for _ in range(len(xs))]
    assert out == sorted(xs, reverse=True)
