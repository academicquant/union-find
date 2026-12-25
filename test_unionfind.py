import itertools
import random
import unittest

from unionfind import UnionFind, count_components, redundant_edge, kruskal


def slow_components(n, edges):
    """Flood fill from every node not yet seen."""
    near = {i: set() for i in range(n)}
    for a, b in edges:
        near[a].add(b)
        near[b].add(a)
    seen, groups = set(), []
    for i in range(n):
        if i in seen:
            continue
        group, todo = set(), [i]
        while todo:
            x = todo.pop()
            if x not in group:
                group.add(x)
                todo.extend(near[x] - group)
        seen |= group
        groups.append(group)
    return groups


class UnionFindTests(unittest.TestCase):
    def test_known_answers(self):
        self.assertEqual(count_components(5, [(0, 1), (1, 2), (3, 4)]), 2)
        self.assertEqual(count_components(3, []), 3)
        self.assertEqual(redundant_edge([(1, 2), (1, 3), (2, 3)]), (2, 3))
        self.assertIsNone(redundant_edge([(1, 2), (2, 3), (3, 4)]))
        self.assertEqual(kruskal(4, [(1, 0, 1), (4, 0, 2), (3, 1, 2), (2, 2, 3), (5, 1, 3)])[0], 6)

    def test_union_reports_whether_anything_changed(self):
        uf = UnionFind("abc")
        self.assertTrue(uf.union("a", "b"))
        self.assertFalse(uf.union("b", "a"))
        self.assertEqual((uf.groups, uf.group_size("a"), uf.group_size("c")), (2, 2, 1))
        self.assertFalse(uf.connected("a", "z"))        # an unseen item starts on its own
        self.assertEqual(uf.groups, 3)

    def test_random_graphs_against_a_flood_fill(self):
        rng = random.Random(2026)
        for _ in range(3_000):
            n = rng.randint(1, 14)
            edges = [(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 16))]
            groups = slow_components(n, edges)
            uf = UnionFind(range(n))
            for a, b in edges:
                uf.union(a, b)
            self.assertEqual(uf.groups, len(groups), edges)
            self.assertEqual(count_components(n, edges), len(groups))
            for g in groups:
                for x in g:
                    self.assertEqual(uf.group_size(x), len(g))
                    self.assertEqual({y for y in range(n) if uf.connected(x, y)}, g)

    def test_kruskal_against_every_spanning_tree(self):
        rng = random.Random(11)
        for _ in range(300):
            n = rng.randint(2, 6)
            pairs = [p for p in itertools.combinations(range(n), 2) if rng.random() < 0.7]
            edges = [(rng.randint(1, 9), a, b) for a, b in pairs]
            if count_components(n, pairs) != 1:
                continue
            best = min(sum(w for w, _, _ in tree) for tree in itertools.combinations(edges, n - 1)
                       if count_components(n, [(a, b) for _, a, b in tree]) == 1)
            total, used = kruskal(n, edges)
            self.assertEqual(total, best, edges)
            self.assertEqual(len(used), n - 1)

    def test_a_long_chain_stays_fast_and_shallow(self):
        n = 200_000
        uf = UnionFind(range(n))
        for i in range(n - 1):
            uf.union(i, i + 1)
        self.assertEqual((uf.groups, uf.group_size(0)), (1, n))
        self.assertTrue(uf.connected(0, n - 1))


if __name__ == "__main__":
    unittest.main()
