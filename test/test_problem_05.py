import ast
import inspect
import random

import pytest

import problem_05
from problem_05 import BST


def _build(keys):
    t = BST()
    for k in keys:
        t.insert(k)
    return t


def _check_bst(node, lo=None, hi=None):
    if node is None:
        return
    assert (lo is None or lo < node.key) and (hi is None or node.key < hi), f"{node.key} 자리가 BST 규칙을 어깁니다"
    _check_bst(node.left, lo, node.key)
    _check_bst(node.right, node.key, hi)


def test_정렬_함수를_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_05))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            f = node.func
            assert not (isinstance(f, ast.Name) and f.id == "sorted"), "inorder는 sorted() 없이 중위 순회로 만드세요"
            assert not (isinstance(f, ast.Attribute) and f.attr == "sort"), "inorder는 .sort() 없이 중위 순회로 만드세요"


def test_모의고사_예시():
    t = _build([50, 30, 70, 20, 40, 60, 80, 35, 45])
    r = t.root
    assert (r.key, r.left.key, r.right.key) == (50, 30, 70)
    assert (r.left.right.left.key, r.left.right.right.key) == (35, 45)
    assert t.inorder() == [20, 30, 35, 40, 45, 50, 60, 70, 80]
    assert t.search_path(42) == [50, 30, 40, 45]
    assert t.contains(42) is False
    assert t.search_path(35) == [50, 30, 40, 35]
    assert t.contains(35) is True
    assert t.height() == 3
    assert t.min() == 20
    assert len(t) == 9


def test_중복은_넣지_않는다():
    t = _build([5, 3, 8])
    assert t.insert(3) is False
    assert t.insert(4) is True
    assert len(t) == 4
    assert t.inorder() == [3, 4, 5, 8]


def test_빈_트리():
    t = BST()
    assert t.height() == -1
    assert t.inorder() == []
    assert t.contains(1) is False
    assert t.search_path(1) == []
    assert len(t) == 0
    with pytest.raises(ValueError):
        t.min()
    t.insert(7)
    assert t.height() == 0 and t.min() == 7


def test_편향_트리와_균형_트리():
    assert _build(range(1, 8)).height() == 6
    assert _build([4, 2, 6, 1, 3, 5, 7]).height() == 2


def test_무작위():
    rng = random.Random(114)
    for _ in range(60):
        keys = [rng.randint(0, 200) for _ in range(rng.randint(0, 60))]
        t = _build(keys)
        _check_bst(t.root)
        assert t.inorder() == sorted(set(keys))
        assert len(t) == len(set(keys))
        for q in range(-1, 202, 7):
            assert t.contains(q) == (q in set(keys))
            path = t.search_path(q)
            if q in set(keys):
                assert path and path[-1] == q
        if keys:
            assert t.min() == min(keys)


def test_만_개를_넣어도_빠르다():
    rng = random.Random(115)
    keys = rng.sample(range(10**6), 10_000)
    t = _build(keys)
    assert len(t) == 10_000
    assert t.height() < 60, "무작위로 넣으면 높이가 log n 근처여야 합니다"
