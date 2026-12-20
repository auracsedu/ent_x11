import ast
import inspect
import random
from collections import deque

import pytest

import problem_03
from problem_03 import CircularQueue


def test_리스트_길이를_바꾸는_연산을_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_03))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            assert node.func.attr not in ("append", "pop", "insert", "extend", "remove"), \
                f".{node.func.attr}()를 쓰지 말고 칸 번호로 넣고 빼세요"
        assert not isinstance(node, ast.Delete), "del을 쓰지 마세요"
        if isinstance(node, ast.Name):
            assert node.id != "deque", "deque를 쓰지 말고 직접 만드세요"


def test_예시():
    q = CircularQueue(4)
    for x in ["a", "b", "c"]:
        q.enqueue(x)
    assert q.a == ["a", "b", "c", None]
    assert [q.dequeue(), q.dequeue()] == ["a", "b"]
    assert q.a == [None, None, "c", None], "dequeue한 칸은 None으로 비웁니다"
    assert (q.head, q.size) == (2, 1)
    for x in ["d", "e", "f"]:
        q.enqueue(x)
    assert q.a == ["e", "f", "c", "d"], "끝 칸 다음은 0번 칸입니다: (head + size) % capacity"
    assert (q.head, q.size) == (2, 4)
    assert q.front() == "c"
    assert len(q) == 4
    assert q.is_full()
    with pytest.raises(IndexError):
        q.enqueue("g")


def test_가득_참과_빔():
    q = CircularQueue(3)
    assert q.is_empty() and not q.is_full()
    with pytest.raises(IndexError):
        q.dequeue()
    with pytest.raises(IndexError):
        q.front()
    q.enqueue("a")
    q.enqueue("b")
    q.enqueue("c")
    assert q.is_full() and not q.is_empty()
    with pytest.raises(IndexError):
        q.enqueue("d")
    assert len(q.a) == 3
    assert q.dequeue() == "a"
    q.enqueue("d")
    assert [q.dequeue() for _ in range(3)] == ["b", "c", "d"]
    assert q.is_empty()


def test_front는_꺼내지_않는다():
    q = CircularQueue(2)
    q.enqueue(10)
    assert q.front() == 10
    assert q.front() == 10
    assert len(q) == 1


def test_선입선출_무작위():
    rng = random.Random(111)
    for cap in (1, 2, 5, 8):
        q = CircularQueue(cap)
        model = deque()
        for _ in range(400):
            if model and (len(model) == cap or rng.random() < 0.5):
                assert q.dequeue() == model.popleft()
            else:
                x = rng.randint(0, 999)
                q.enqueue(x)
                model.append(x)
            assert len(q) == len(model)
            assert len(q.a) == cap, "self.a의 길이는 바뀌면 안 됩니다"
            assert q.is_full() == (len(model) == cap)
            if model:
                assert q.front() == model[0]
