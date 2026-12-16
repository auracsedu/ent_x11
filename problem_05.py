"""
문제 5. 이진 탐색 트리 (BST)

이진 탐색 트리 ADT 를 class 로 구현합니다. (교재 3.4)
모든 노드에서 "왼쪽 서브 트리 < 노드 < 오른쪽 서브 트리" 가 성립해야 합니다.

    | 메서드             | 하는 일                                                         |
    | ------------------ | --------------------------------------------------------------- |
    | insert(key)        | key 를 넣고 True. 이미 있으면 아무것도 하지 않고 False            |
    | contains(key)      | key 가 있으면 True                                              |
    | search_path(key)   | key 를 찾을 때 비교하는 노드의 key 를 차례대로 담은 리스트       |
    | inorder()          | 중위 순회 결과 (= 오름차순 정렬된 리스트)                        |
    | min()              | 가장 작은 key. 비었으면 ValueError                              |
    | height()           | 트리의 높이 (루트만 있으면 0, 비었으면 -1)                       |
    | len(t)             | 노드의 개수                                                     |

예시 (11주차 모의고사 2-(3)과 같습니다)
    t = BST()
    for k in [50, 30, 70, 20, 40, 60, 80, 35, 45]:
        t.insert(k)
    t.inorder()         -> [20, 30, 35, 40, 45, 50, 60, 70, 80]
    t.search_path(42)   -> [50, 30, 40, 45]       # 45 의 왼쪽이 비어 있어 실패
    t.contains(42)      -> False
    t.search_path(35)   -> [50, 30, 40, 35]
    t.height()          -> 3
    t.min()             -> 20
    t.insert(40)        -> False                  # 이미 있음
    len(t)              -> 9

    u = BST()
    for k in range(1, 8): u.insert(k)
    u.height()          -> 6                      # 한쪽으로만 이어진 편향 트리

생각하는 법
    - 탐색: 루트부터 key 와 비교해 작으면 왼쪽, 크면 오른쪽으로 내려갑니다.
      None 에 닿으면 없는 것입니다. while 반복문 하나로 됩니다.
    - 삽입: 탐색처럼 내려가다 닿은 빈자리에 새 Node 를 붙입니다.
      "빈자리에 붙이려면 그 부모를 알고 있어야 한다" 가 핵심입니다.
    - 높이는 재귀로: 빈 트리는 -1, 노드는 1 + max(왼쪽 높이, 오른쪽 높이).
      재귀를 하려면 메서드 안에 노드를 받는 함수를 하나 더 두거나,
      노드를 인자로 받는 보조 메서드 self._height(node) 를 만드세요.
"""


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self.size = 0

    def insert(self, key) -> bool:
        raise NotImplementedError

    def contains(self, key) -> bool:
        raise NotImplementedError

    def search_path(self, key) -> list:
        raise NotImplementedError

    def inorder(self) -> list:
        raise NotImplementedError

    def min(self):
        raise NotImplementedError

    def height(self) -> int:
        raise NotImplementedError

    def __len__(self) -> int:
        return self.size
