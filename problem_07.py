"""
문제 7. 그래프 만들고 탐색하기 (build_graph, dfs, bfs_dist, count_components)

정점이 1 ~ n 이고 간선이 edges 인 무방향 그래프를 다룹니다. (교재 4장)

(1) build_graph(n, edges)
    인접 리스트를 딕셔너리로 만들어 돌려줍니다. {정점: [이웃, ...]}
    - 1 ~ n 이 모두 키로 있어야 합니다. (이웃이 없으면 빈 리스트)
    - 무방향이므로 간선 (u, v) 는 u 의 목록에 v, v 의 목록에 u 를 넣습니다.
    - 이웃 목록은 오름차순으로 정렬합니다. (그래야 탐색 순서가 하나로 정해짐)

(2) dfs(graph, start)
    start 부터 깊이 우선 탐색한 방문 순서를 리스트로 돌려줍니다.
    이웃은 목록의 앞에서부터(작은 번호부터) 봅니다. 재귀로 써도, 스택으로 써도 됩니다.

(3) bfs_dist(graph, start)
    start 부터 너비 우선 탐색하여 {정점: start 에서의 최단 거리(간선 수)} 를 돌려줍니다.
    갈 수 없는 정점은 넣지 않습니다. 큐(collections.deque)를 씁니다.

(4) count_components(graph)
    서로 이어진 정점끼리 한 덩어리로 볼 때 덩어리(연결 요소)의 개수를 돌려줍니다.
    아직 방문하지 않은 정점에서 탐색을 시작할 때마다 덩어리가 하나 늘어납니다.

예시 (11주차 모의고사 5번의 그래프)
    g = build_graph(6, [(1, 4), (1, 2), (2, 5), (4, 3), (4, 5), (3, 6), (5, 6)])
    g                -> {1: [2, 4], 2: [1, 5], 3: [4, 6], 4: [1, 3, 5], 5: [2, 4, 6], 6: [3, 5]}
    dfs(g, 1)        -> [1, 2, 5, 4, 3, 6]
    bfs_dist(g, 1)   -> {1: 0, 2: 1, 4: 1, 5: 2, 3: 2, 6: 3}
    count_components(g)   -> 1

    h = build_graph(5, [(1, 2), (4, 5)])
    h                -> {1: [2], 2: [1], 3: [], 4: [5], 5: [4]}
    count_components(h)   -> 3        # {1, 2}, {3}, {4, 5}
    bfs_dist(h, 1)   -> {1: 0, 2: 1}

힌트
    - 방문한 정점은 집합(set)에 넣어 두면 "이미 갔나?" 를 O(1) 에 확인합니다.
    - 재귀 DFS 는 정점이 아주 많으면 재귀 깊이 제한에 걸립니다. 이 문제의 테스트는
      정점 1000개 이하라 괜찮습니다.
"""
from collections import deque


def build_graph(n: int, edges: list) -> dict:
    raise NotImplementedError


def dfs(graph: dict, start: int) -> list:
    raise NotImplementedError


def bfs_dist(graph: dict, start: int) -> dict:
    raise NotImplementedError


def count_components(graph: dict) -> int:
    raise NotImplementedError
