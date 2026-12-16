import random
from collections import deque

from problem_07 import bfs_dist, build_graph, count_components, dfs

EDGES = [(1, 4), (1, 2), (2, 5), (4, 3), (4, 5), (3, 6), (5, 6)]


def _ref_graph(n, edges):
    g = {v: set() for v in range(1, n + 1)}
    for u, v in edges:
        g[u].add(v)
        g[v].add(u)
    return {v: sorted(s) for v, s in g.items()}


def _ref_dfs(g, s):
    seen, order, st = set(), [], [s]
    while st:
        v = st.pop()
        if v in seen:
            continue
        seen.add(v)
        order.append(v)
        for w in reversed(g[v]):
            if w not in seen:
                st.append(w)
    return order


def _ref_bfs(g, s):
    d = {s: 0}
    q = deque([s])
    while q:
        v = q.popleft()
        for w in g[v]:
            if w not in d:
                d[w] = d[v] + 1
                q.append(w)
    return d


def _rand_edges(rng, n, m):
    edges = set()
    while len(edges) < m:
        u, v = rng.randint(1, n), rng.randint(1, n)
        if u != v and (v, u) not in edges:
            edges.add((u, v))
    return list(edges)


def test_인접_리스트():
    assert build_graph(6, EDGES) == {1: [2, 4], 2: [1, 5], 3: [4, 6], 4: [1, 3, 5], 5: [2, 4, 6], 6: [3, 5]}
    assert build_graph(5, [(1, 2), (4, 5)]) == {1: [2], 2: [1], 3: [], 4: [5], 5: [4]}
    assert build_graph(1, []) == {1: []}


def test_모의고사_예시():
    g = build_graph(6, EDGES)
    assert dfs(g, 1) == [1, 2, 5, 4, 3, 6]
    assert bfs_dist(g, 1) == {1: 0, 2: 1, 4: 1, 5: 2, 3: 2, 6: 3}
    assert count_components(g) == 1


def test_시작_정점이_다르면_순서도_다르다():
    g = build_graph(6, EDGES)
    assert dfs(g, 6) == [6, 3, 4, 1, 2, 5]
    assert bfs_dist(g, 6) == {6: 0, 3: 1, 5: 1, 4: 2, 2: 2, 1: 3}


def test_떨어진_그래프():
    h = build_graph(5, [(1, 2), (4, 5)])
    assert count_components(h) == 3
    assert bfs_dist(h, 1) == {1: 0, 2: 1}
    assert dfs(h, 3) == [3]
    assert count_components(build_graph(4, [])) == 4


def test_무작위():
    rng = random.Random(118)
    for _ in range(60):
        n = rng.randint(1, 30)
        m = rng.randint(0, min(60, n * (n - 1) // 2))
        edges = _rand_edges(rng, n, m)
        g = build_graph(n, edges)
        assert g == _ref_graph(n, edges)
        s = rng.randint(1, n)
        assert dfs(g, s) == _ref_dfs(g, s)
        assert bfs_dist(g, s) == _ref_bfs(g, s)
        comps, seen = 0, set()
        for v in range(1, n + 1):
            if v not in seen:
                comps += 1
                seen |= set(_ref_bfs(g, v))
        assert count_components(g) == comps


def test_정점_1000개():
    rng = random.Random(119)
    n = 1000
    edges = [(i, i + 1) for i in range(1, n, 2)] + _rand_edges(rng, n, 1500)
    g = build_graph(n, edges)
    assert bfs_dist(g, 1) == _ref_bfs(g, 1)
    assert count_components(g) >= 1
