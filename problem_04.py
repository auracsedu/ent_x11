"""
문제 4. 이진 트리 만들기와 순회 (from_array, preorder, inorder, postorder, level_order)

노드 class Node 는 써 두었습니다. 다섯 함수를 작성하세요. (교재 3.2, 3.3)

(1) from_array(T)
    배열 표현 T 로 연결된 트리를 만들고 루트 Node 를 돌려줍니다.
    - 루트는 0번, i번 노드의 왼쪽 자식은 2i+1번, 오른쪽 자식은 2i+2번입니다.
    - None 인 칸이나 T 의 길이를 넘는 칸은 노드가 없는 자리입니다.
    - T 가 비었거나 T[0] 이 None 이면 None 을 돌려줍니다.

(2) preorder(root), inorder(root), postorder(root)
    전위(루트 -> 왼 -> 오), 중위(왼 -> 루트 -> 오), 후위(왼 -> 오 -> 루트) 순서로
    방문한 key 를 리스트로 돌려줍니다. 재귀로 씁니다.

(3) level_order(root)
    위층부터, 같은 층에서는 왼쪽부터 방문한 key 의 리스트를 돌려줍니다.
    큐(collections.deque)를 씁니다.

    빈 트리(root 가 None)이면 네 순회 모두 [] 입니다.

예시 (교재 3.3의 트리)
    root = from_array(["A", "B", "C", "D", "E", "F"])
    preorder(root)      -> ["A", "B", "D", "E", "C", "F"]
    inorder(root)       -> ["D", "B", "E", "A", "F", "C"]
    postorder(root)     -> ["D", "E", "B", "F", "C", "A"]
    level_order(root)   -> ["A", "B", "C", "D", "E", "F"]

    (11주차 모의고사 2번의 트리)
    root = from_array(["A", "B", "C", "D", "E", None, "F", None, None, "G"])
    root.right.left     -> None            # 5번 칸이 None
    root.left.right.left.key   -> "G"      # 9번 = 4번(E)의 왼쪽 자식
    inorder(root)       -> ["D", "B", "G", "E", "A", "C", "F"]

생각하는 법
    - from_array 는 "i번 칸으로 노드를 만드는 함수" build(i) 를 안에 하나 두면 쉽습니다.
      build(i) 는 칸이 없으면 None, 있으면 Node 를 만들고 left = build(2i+1),
      right = build(2i+2) 로 채웁니다.
    - 순회 세 가지는 "자기 key 를 언제 넣느냐" 만 다릅니다.
    - 레벨 순회: 루트를 큐에 넣고, 하나 꺼낼 때마다 그 노드의 왼쪽, 오른쪽 자식을
      (있으면) 큐에 넣습니다. 큐가 빌 때까지 반복합니다.
"""
from collections import deque


class Node:
    def __init__(self, key, left=None, right=None):
        self.key = key
        self.left = left
        self.right = right


def from_array(T: list):
    raise NotImplementedError


def preorder(root) -> list:
    raise NotImplementedError


def inorder(root) -> list:
    raise NotImplementedError


def postorder(root) -> list:
    raise NotImplementedError


def level_order(root) -> list:
    raise NotImplementedError
