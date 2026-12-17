import ast
import inspect
import random

import pytest

import problem_04
from problem_04 import print_order, when_printed


def _ref(priorities):
    q = list(enumerate(priorities))
    out = []
    while q:
        i, p = q[0]
        q = q[1:]
        if any(o > p for _, o in q):
            q.append((i, p))
        else:
            out.append(i)
    return out


def test_리스트_앞에서_빼지_않는다():
    tree = ast.parse(inspect.getsource(problem_04))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if node.func.attr == "pop":
                assert not node.args, "pop(0)은 O(n)입니다. deque의 popleft()를 쓰세요"
            assert node.func.attr != "insert", "insert(0, ...)은 O(n)입니다. deque를 쓰세요"


def test_예시():
    assert print_order([2, 1, 3, 2]) == [2, 3, 0, 1]
    assert when_printed([2, 1, 3, 2], 2) == 1
    assert when_printed([2, 1, 3, 2], 0) == 3
    assert print_order([1, 1, 9, 1, 1, 1]) == [2, 3, 4, 5, 0, 1]
    assert when_printed([1, 1, 9, 1, 1, 1], 0) == 5


def test_작은_경우():
    assert print_order([]) == []
    assert print_order([7]) == [0]
    assert when_printed([7], 0) == 1
    assert print_order([3, 3, 3]) == [0, 1, 2], "중요도가 모두 같으면 원래 순서대로"
    assert print_order([1, 2, 3]) == [2, 1, 0]
    assert print_order([3, 2, 1]) == [0, 1, 2]


def test_무작위():
    rng = random.Random(401)
    for _ in range(300):
        pr = [rng.randint(1, 5) for _ in range(rng.randint(1, 15))]
        want = _ref(pr)
        assert print_order(pr) == want, pr
        t = rng.randrange(len(pr))
        assert when_printed(pr, t) == want.index(t) + 1, (pr, t)


@pytest.mark.timeout(10)
def test_문서_1000개():
    rng = random.Random(402)
    pr = [rng.randint(1, 9) for _ in range(1000)]
    assert print_order(pr) == _ref(pr)
