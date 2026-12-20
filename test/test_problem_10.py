import ast
import inspect
import random
from collections import deque

import pytest

import problem_10
from problem_10 import Graph, from_edges

EDGES = [(2, 5), (1, 3), (3, 5), (1, 2), (5, 6), (6, 7), (4, 6)]


def _ref_adj(n, edges):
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


def test_정점과_간선_넣기():
    g = Graph()
    assert len(g) == 0 and g.edge_count() == 0 and g.vertices() == []
    for v in [3, 1, 2]:
        g.add_vertex(v)
    g.add_vertex(1)
    assert len(g) == 3, "이미 있는 정점을 다시 넣어도 그대로입니다"
    assert g.vertices() == [1, 2, 3]
    g.add_edge(1, 2)
    g.add_edge(2, 1)
    assert g.edge_count() == 1, "이미 있는 간선을 다시 넣어도 그대로입니다"
    assert g.has_edge(1, 2) and g.has_edge(2, 1)
    assert not g.has_edge(1, 3)
    assert g.neighbors(2) == [1]
    assert g.degree(3) == 0 and g.neighbors(3) == []


def test_사전조건():
    g = Graph()
    g.add_vertex(1)
    g.add_vertex(2)
    with pytest.raises(KeyError):
        g.add_edge(1, 9)
    with pytest.raises(ValueError):
        g.add_edge(1, 1)
    with pytest.raises(KeyError):
        g.remove_edge(1, 2)
    with pytest.raises(KeyError):
        g.neighbors(9)
    with pytest.raises(KeyError):
        g.degree(9)
    with pytest.raises(KeyError):
        g.dfs(9)
    with pytest.raises(KeyError):
        g.bfs_dist(9)
    assert g.has_edge(9, 1) is False, "has_edge는 없는 정점이어도 False입니다"


def test_이웃_리스트는_새_리스트():
    g = from_edges(3, [(1, 2), (1, 3)])
    nb = g.neighbors(1)
    assert nb == [2, 3]
    nb.append(99)
    assert g.neighbors(1) == [2, 3], "돌려준 리스트를 고쳐도 그래프는 바뀌면 안 됩니다"
    vs = g.vertices()
    vs.clear()
    assert len(g) == 3


def test_예시():
    g = from_edges(7, EDGES)
    assert isinstance(g, Graph)
    assert (len(g), g.edge_count()) == (7, 7)
    assert g.neighbors(5) == [2, 3, 6]
    assert g.degree(6) == 3
    assert g.has_edge(5, 3) and not g.has_edge(1, 5)
    assert g.dfs(1) == [1, 2, 5, 3, 6, 4, 7]
    assert g.bfs_dist(1) == {1: 0, 2: 1, 3: 1, 5: 2, 6: 3, 4: 4, 7: 4}
    assert g.count_components() == 1
    assert g.dfs(7) == [7, 6, 4, 5, 2, 1, 3]

    g.remove_edge(6, 5)
    assert g.neighbors(6) == [4, 7] and g.neighbors(5) == [2, 3]
    assert g.edge_count() == 6
    assert g.count_components() == 2
    with pytest.raises(KeyError):
        g.remove_edge(5, 6)
    with pytest.raises(KeyError):
        g.add_edge(1, 8)
    g.add_vertex(8)
    assert g.count_components() == 3


def test_from_edges는_ADT_연산만_쓴다():
    tree = ast.parse(inspect.getsource(problem_10.from_edges))
    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute):
            assert node.attr != "adj", "from_edges에서는 g.adj를 직접 만지지 말고 add_vertex, add_edge를 쓰세요"


def test_떨어진_그래프():
    h = from_edges(5, [(1, 2), (4, 5)])
    assert h.count_components() == 3
    assert h.bfs_dist(1) == {1: 0, 2: 1}
    assert h.dfs(3) == [3]
    assert from_edges(4, []).count_components() == 4
    assert Graph().count_components() == 0


def test_무작위():
    rng = random.Random(1001)
    for _ in range(60):
        n = rng.randint(1, 30)
        m = rng.randint(0, min(60, n * (n - 1) // 2))
        edges = _rand_edges(rng, n, m)
        g = from_edges(n, edges)
        ref = _ref_adj(n, edges)
        assert g.vertices() == list(range(1, n + 1))
        assert g.edge_count() == m
        for v in range(1, n + 1):
            assert g.neighbors(v) == ref[v]
            assert g.degree(v) == len(ref[v])
        s = rng.randint(1, n)
        assert g.dfs(s) == _ref_dfs(ref, s)
        assert g.bfs_dist(s) == _ref_bfs(ref, s)
        comps, seen = 0, set()
        for v in range(1, n + 1):
            if v not in seen:
                comps += 1
                seen |= set(_ref_bfs(ref, v))
        assert g.count_components() == comps
        if edges:
            u, v = rng.choice(edges)
            g.remove_edge(v, u)
            assert not g.has_edge(u, v) and g.edge_count() == m - 1


@pytest.mark.timeout(10)
def test_정점_1000개():
    rng = random.Random(1002)
    n = 1000
    edges = [(i, i + 1) for i in range(1, n, 2)] + _rand_edges(rng, n, 1500)
    edges = list({(min(u, v), max(u, v)) for u, v in edges})
    g = from_edges(n, edges)
    ref = _ref_adj(n, edges)
    assert g.bfs_dist(1) == _ref_bfs(ref, 1)
    assert g.count_components() >= 1
