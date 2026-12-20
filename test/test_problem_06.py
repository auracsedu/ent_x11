import random

from problem_06 import Node, from_array, inorder, level_order, postorder, preorder


def _count(n):
    return 0 if n is None else 1 + _count(n.left) + _count(n.right)


def test_from_array_모양():
    root = from_array(["M", "K", "T", "H", None, "P", "W", None, "J"])
    assert isinstance(root, Node) and root.key == "M"
    assert root.left.key == "K" and root.right.key == "T"
    assert root.left.right is None, "None 칸은 노드가 없는 자리입니다"
    assert root.right.left.key == "P" and root.right.right.key == "W"
    assert root.left.left.right.key == "J", "8번 칸은 3번(H)의 오른쪽 자식입니다"
    assert root.left.left.left is None, "7번 칸이 None입니다"
    assert root.right.left.left is None, "11번 칸은 T의 길이를 넘으므로 노드가 없습니다"
    assert _count(root) == 7


def test_빈_트리():
    assert from_array([]) is None
    assert from_array([None, "X"]) is None
    for f in (preorder, inorder, postorder, level_order):
        assert f(None) == []


def test_교재_예시():
    root = from_array(["A", "B", "C", "D", "E", "F"])
    assert preorder(root) == ["A", "B", "D", "E", "C", "F"]
    assert inorder(root) == ["D", "B", "E", "A", "F", "C"]
    assert postorder(root) == ["D", "E", "B", "F", "C", "A"]
    assert level_order(root) == ["A", "B", "C", "D", "E", "F"]


def test_빈칸_있는_트리():
    root = from_array(["M", "K", "T", "H", None, "P", "W", None, "J"])
    assert preorder(root) == ["M", "K", "H", "J", "T", "P", "W"]
    assert inorder(root) == ["H", "J", "K", "M", "P", "T", "W"]
    assert postorder(root) == ["J", "H", "K", "P", "W", "T", "M"]
    assert level_order(root) == ["M", "K", "T", "H", "P", "W", "J"]


def test_직접_만든_트리도_순회한다():
    root = Node(1, Node(2, None, Node(4)), Node(3, Node(5)))
    assert preorder(root) == [1, 2, 4, 3, 5]
    assert inorder(root) == [2, 4, 1, 5, 3]
    assert postorder(root) == [4, 2, 5, 3, 1]
    assert level_order(root) == [1, 2, 3, 4, 5]


def test_완전_이진_트리는_레벨_순회가_배열_순서():
    rng = random.Random(113)
    for n in range(1, 40):
        T = [rng.randint(0, 99) for _ in range(n)]
        root = from_array(T)
        assert level_order(root) == T
        assert len(preorder(root)) == len(inorder(root)) == len(postorder(root)) == n
