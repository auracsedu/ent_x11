import ast
import inspect
import random

import pytest

import problem_01
from problem_01 import Stack, to_base


def test_push_pop_top():
    s = Stack()
    s.push("x")
    s.push("y")
    s.push("z")
    assert s.top() == "z", "top()은 맨 위(가장 나중에 넣은 것)를 돌려줘야 합니다"
    assert len(s) == 3, "top()은 원소를 빼면 안 됩니다"
    assert s.pop() == "z"
    assert s.pop() == "y"
    assert len(s) == 1
    assert s.is_empty() is False
    assert s.pop() == "x"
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


def test_진법_예시():
    assert to_base(13, 2) == "1101"
    assert to_base(255, 16) == "FF"
    assert to_base(100, 8) == "144"
    assert to_base(0, 2) == "0"
    assert to_base(7, 10) == "7"


def _ref_base(n, b):
    d = "0123456789ABCDEF"
    out = ""
    while True:
        out = d[n % b] + out
        n //= b
        if n == 0:
            return out


def test_진법_무작위():
    rng = random.Random(111)
    for _ in range(500):
        n = rng.randint(0, 10**12)
        b = rng.randint(2, 16)
        assert to_base(n, b) == _ref_base(n, b), (n, b)
        assert int(to_base(n, b), b) == n


def test_to_base는_Stack을_쓰고_내장_변환을_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_01.to_base))
    names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
    assert "Stack" in names, "to_base 안에서 Stack()을 만들어 쓰세요"
    for bad in ("bin", "hex", "oct", "format"):
        assert bad not in names, f"{bad}()를 쓰지 말고 나눗셈과 스택으로 만드세요"
    for node in ast.walk(tree):
        assert not isinstance(node, ast.JoinedStr) or all(
            not isinstance(v, ast.FormattedValue) or v.format_spec is None for v in node.values
        ), "f-string의 진법 서식을 쓰지 마세요"
