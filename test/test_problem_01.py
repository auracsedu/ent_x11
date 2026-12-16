import ast
import inspect
import random

import pytest

import problem_01
from problem_01 import Stack, is_balanced


def test_push_pop_top():
    s = Stack()
    s.push(1)
    s.push(2)
    s.push(3)
    assert s.top() == 3, "top()은 맨 위(가장 나중에 넣은 것)를 돌려줘야 합니다"
    assert len(s) == 3, "top()은 원소를 빼면 안 됩니다"
    assert s.pop() == 3
    assert s.pop() == 2
    assert len(s) == 1
    assert s.is_empty() is False
    assert s.pop() == 1
    assert s.is_empty() is True
    assert len(s) == 0


def test_빈_스택에서_pop_top은_IndexError():
    s = Stack()
    with pytest.raises(IndexError):
        s.pop()
    with pytest.raises(IndexError):
        s.top()
    s.push("a")
    s.pop()
    with pytest.raises(IndexError):
        s.pop()


def test_스택은_서로_독립():
    a = Stack()
    b = Stack()
    a.push(1)
    assert b.is_empty(), "items를 class 변수로 만들면 모든 스택이 리스트 하나를 같이 씁니다. __init__ 안에서 self.items = [] 로 만드세요"


def test_후입선출_무작위():
    rng = random.Random(110)
    s = Stack()
    model = []
    for _ in range(500):
        if model and rng.random() < 0.45:
            assert s.pop() == model.pop()
        else:
            x = rng.randint(0, 99)
            s.push(x)
            model.append(x)
        assert len(s) == len(model)
        if model:
            assert s.top() == model[-1]


def test_괄호_예시():
    assert is_balanced("{[()]}") is True
    assert is_balanced("([)]") is False
    assert is_balanced("(()") is False
    assert is_balanced("())") is False
    assert is_balanced("print(a[0])") is True


def test_괄호_더():
    assert is_balanced("") is True
    assert is_balanced("abc") is True
    assert is_balanced(")(") is False
    assert is_balanced("{") is False
    assert is_balanced("}") is False
    assert is_balanced("((([[[{{{}}}]]])))") is True
    assert is_balanced("f(x) + g[y] * {z}") is True
    assert is_balanced("([]{}())") is True
    assert is_balanced("([]{}()") is False


def test_is_balanced는_Stack을_쓴다():
    tree = ast.parse(inspect.getsource(problem_01.is_balanced))
    names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
    assert "Stack" in names, "is_balanced 안에서 Stack()을 만들어 쓰세요"
