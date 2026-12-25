"""Union-find (disjoint sets) with path compression and union by size.

`find` and `union` run in near-constant time on average. Items can be anything hashable
and are added the first time they are seen.
"""


class UnionFind:
    def __init__(self, items=()):
        self.parent, self.size, self.groups = {}, {}, 0
        for x in items:
            self.add(x)

    def add(self, x):
        if x not in self.parent:
            self.parent[x], self.size[x] = x, 1
            self.groups += 1

    def find(self, x):
        """The representative of x's group."""
        self.add(x)
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:               # second walk: point everything on the path at the root
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        """Join the groups of a and b. False if they were already together."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra                         # the smaller tree goes under the larger
        self.size[ra] += self.size[rb]
        self.groups -= 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)

    def group_size(self, x):
        return self.size[self.find(x)]


def count_components(n, edges):
    """Connected components of an undirected graph on nodes 0..n-1."""
    uf = UnionFind(range(n))
    for a, b in edges:
        uf.union(a, b)
    return uf.groups


def redundant_edge(edges):
    """The first edge that closes a cycle, or None if the edges form a forest."""
    uf = UnionFind()
    for a, b in edges:
        if not uf.union(a, b):
            return (a, b)
    return None


def kruskal(n, weighted_edges):
    """Minimum spanning forest: (total weight, edges used). Edges are (weight, a, b)."""
    uf, total, used = UnionFind(range(n)), 0, []
    for w, a, b in sorted(weighted_edges):
        if uf.union(a, b):
            total += w
            used.append((w, a, b))
    return total, used


if __name__ == "__main__":
    print(count_components(5, [(0, 1), (1, 2), (3, 4)]))             # 2
    print(redundant_edge([(1, 2), (1, 3), (2, 3)]))                  # (2, 3)
    print(kruskal(4, [(1, 0, 1), (4, 0, 2), (3, 1, 2), (2, 2, 3), (5, 1, 3)])[0])   # 6
