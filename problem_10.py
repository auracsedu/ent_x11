"""
문제 10. 그래프 ADT (Graph, from_edges)

교재 4장의 무방향 그래프를 ADT 로 명세하고 class 로 구현합니다.
안쪽은 인접 리스트로 만듭니다. 정점마다 이웃의 집합을 두는 딕셔너리입니다.

    self.adj = {정점: {이웃, 이웃, ...}, ...}

(1) class Graph 의 명세

    | 연산              | 입력       | 출력          | 사전조건                 | 효과                         |
    | ----------------- | ---------- | ------------- | ------------------------ | ---------------------------- |
    | add_vertex(v)     | 정점 v     | —             | 없음                     | v 추가 (이미 있으면 그대로)  |
    | add_edge(u, v)    | 정점 u, v  | —             | u, v 가 있음, u ≠ v      | 간선 추가 (이미 있으면 그대로)|
    | remove_edge(u, v) | 정점 u, v  | —             | 간선 (u, v) 가 있음      | 간선 제거                    |
    | has_edge(u, v)    | 정점 u, v  | 참 · 거짓     | 없음                     | 변화 없음                    |
    | neighbors(v)      | 정점 v     | 이웃 리스트   | v 가 있음                | 변화 없음                    |
    | degree(v)         | 정점 v     | 정수          | v 가 있음                | 변화 없음                    |
    | vertices()        | —          | 정점 리스트   | 없음                     | 변화 없음                    |
    | len(g)            | —          | 정수 (정점 수)| 없음                     | 변화 없음                    |
    | edge_count()      | —          | 정수 (간선 수)| 없음                     | 변화 없음                    |

    - 사전조건을 어기면 예외를 일으킵니다.
        없는 정점이나 없는 간선 -> KeyError,   add_edge(v, v) -> ValueError
    - 무방향이므로 add_edge(u, v) 는 u 의 이웃에 v 를, v 의 이웃에 u 를 넣습니다.
      remove_edge 도 양쪽에서 지웁니다. has_edge(u, v) 와 has_edge(v, u) 는 같습니다.
    - neighbors 와 vertices 는 오름차순으로 정렬한 "리스트" 를 돌려줍니다.
      (집합을 그대로 돌려주면 바깥에서 그래프 속을 고칠 수 있으므로 새 리스트로)
    - has_edge 는 없는 정점이 들어와도 예외 없이 False 입니다.

(2) 탐색 연산 (Graph 의 메서드)
    | dfs(start)          | start 부터 깊이 우선 방문 순서 (리스트). 이웃은 작은 번호부터 |
    | bfs_dist(start)     | {정점: start 에서의 최단 거리}. 갈 수 없는 정점은 넣지 않음   |
    | count_components()  | 연결 요소(덩어리)의 개수                                      |
    start 가 없는 정점이면 KeyError 입니다.

(3) from_edges(n, edges)
    정점 1 ~ n 과 간선 목록 edges 로 Graph 를 만들어 돌려줍니다.
    Graph 의 연산(add_vertex, add_edge)만 써서 만드세요. 이것이 "ADT 를 쓰는 쪽" 입니다.

예시
    g = from_edges(7, [(2, 5), (1, 3), (3, 5), (1, 2), (5, 6), (6, 7), (4, 6)])
    len(g), g.edge_count()   -> (7, 7)
    g.neighbors(5)           -> [2, 3, 6]
    g.degree(6)              -> 3
    g.has_edge(5, 3)         -> True
    g.has_edge(1, 5)         -> False
    g.dfs(1)                 -> [1, 2, 5, 3, 6, 4, 7]
    g.bfs_dist(1)            -> {1: 0, 2: 1, 3: 1, 5: 2, 6: 3, 4: 4, 7: 4}
    g.count_components()     -> 1

    g.remove_edge(6, 5)
    g.neighbors(6)           -> [4, 7]
    g.count_components()     -> 2              # {1, 2, 3, 5} 와 {4, 6, 7}
    g.remove_edge(5, 6)      -> KeyError       # 이미 없는 간선
    g.add_edge(1, 8)         -> KeyError       # 8 은 없는 정점
    g.add_vertex(8)
    g.count_components()     -> 3              # 8 혼자 한 덩어리

힌트
    - 간선 수는 모든 정점의 차수를 더해 2 로 나누면 됩니다. (간선 하나가 두 번 세어짐)
    - dfs 는 재귀로 써도 됩니다. 테스트의 정점 수는 1000개 이하입니다.
    - bfs_dist 는 collections.deque 를 큐로 씁니다.
"""
from collections import deque


class Graph:
    def __init__(self):
        self.adj = {}

    def add_vertex(self, v):
        raise NotImplementedError

    def add_edge(self, u, v):
        raise NotImplementedError

    def remove_edge(self, u, v):
        raise NotImplementedError

    def has_edge(self, u, v) -> bool:
        raise NotImplementedError

    def neighbors(self, v) -> list:
        raise NotImplementedError

    def degree(self, v) -> int:
        raise NotImplementedError

    def vertices(self) -> list:
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError

    def edge_count(self) -> int:
        raise NotImplementedError

    def dfs(self, start) -> list:
        raise NotImplementedError

    def bfs_dist(self, start) -> dict:
        raise NotImplementedError

    def count_components(self) -> int:
        raise NotImplementedError


def from_edges(n: int, edges: list) -> Graph:
    raise NotImplementedError
