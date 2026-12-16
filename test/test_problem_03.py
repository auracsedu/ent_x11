import ast
import inspect
import random
from collections import deque

import problem_03
from problem_03 import round_robin


def _rr(jobs, quantum):
    q = deque(jobs)
    now = 0
    out = []
    while q:
        name, left = q.popleft()
        run = min(left, quantum)
        now += run
        if left - run == 0:
            out.append((name, now))
        else:
            q.append((name, left - run))
    return out


def test_pop0을_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_03))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "pop":
            assert not node.args, "pop(0)은 O(n)입니다. deque의 popleft()를 쓰세요"


def test_예시():
    jobs = [("A", 5), ("B", 2), ("C", 4)]
    assert round_robin(jobs, 2) == [("B", 4), ("C", 10), ("A", 11)]
    assert round_robin(jobs, 10) == [("A", 5), ("B", 7), ("C", 11)]
    assert round_robin([], 3) == []


def test_jobs를_바꾸지_않는다():
    jobs = [("A", 5), ("B", 2)]
    round_robin(jobs, 1)
    assert jobs == [("A", 5), ("B", 2)]


def test_quantum이_1():
    assert round_robin([("A", 2), ("B", 1), ("C", 2)], 1) == [("B", 2), ("A", 4), ("C", 5)]


def test_마지막_끝난_시각은_전체_합():
    jobs = [("P1", 7), ("P2", 3), ("P3", 9), ("P4", 1)]
    out = round_robin(jobs, 3)
    assert out[-1][1] == 20
    assert sorted(n for n, _ in out) == ["P1", "P2", "P3", "P4"]


def test_무작위():
    rng = random.Random(112)
    for _ in range(100):
        jobs = [(f"J{i}", rng.randint(1, 12)) for i in range(rng.randint(0, 8))]
        quantum = rng.randint(1, 6)
        assert round_robin(jobs, quantum) == _rr(jobs, quantum)
