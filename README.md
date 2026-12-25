# Union-find in Python: path compression, union by size and Kruskal's algorithm

Union-find is the structure I'd reach for whenever a question asks whether two things have ended up in the same group, and you keep being told about new links between them as you go. It only does two jobs. `find` tells you which group something belongs to and `union` joins two groups together. I think it's worth writing once by hand, because the two small tricks that make it fast are easy to get slightly wrong (I certainly did the first time I tried it).

```python
from unionfind import UnionFind, count_components, redundant_edge, kruskal

uf = UnionFind("abc")
uf.union("a", "b")        # True: two groups became one
uf.union("b", "a")        # False: they were already together
uf.connected("a", "c")    # False

count_components(5, [(0, 1), (1, 2), (3, 4)])        # 2
redundant_edge([(1, 2), (1, 3), (2, 3)])             # (2, 3), the edge that closes a cycle
kruskal(4, [(1, 0, 1), (4, 0, 2), (3, 1, 2), (2, 2, 3), (5, 1, 3)])[0]   # 6
```

## The two tricks

Every item points at a parent, and the item at the top of each tree stands for the whole group. When you call `find`, it walks up to the top and then walks the same path a second time, pointing everything it passed straight at the root, so that the next lookup from any of those items is a single step. That's path compression, and I've written it as two loops instead of a recursive call because a long chain would probably hit Python's recursion limit otherwise.

The other trick is that when two groups are joined, the smaller tree always goes underneath the larger one. If you hang them the other way round the trees can grow tall, whereas this way a tree can only get one level deeper when its group at least doubles in size.

`union` also gives you back whether it changed anything, and I may be wrong but I think that's the detail that makes the applications so short. An edge whose two ends are already connected closes a cycle, which is the whole of `redundant_edge`. Kruskal's algorithm is the same test again, with the edges taken in order of weight.

## Tests

You can run them with `python3 -m unittest test_unionfind` and you'll only need the standard library. The main test builds 3,000 random graphs and compares the groups (and the size of each one) with a plain flood fill from every node. Kruskal is checked on 300 small graphs against the cheapest of every possible spanning tree, which is slow but can't be wrong. There's also a chain of 200,000 unions to make sure a long path doesn't cause any trouble.

## More practice

If you'd like the picture that goes with this, I've drawn the trees step by step (with problems in six languages) at https://academicquant.co.uk/coding-graphs-union-find?utm_source=github&utm_medium=post&utm_campaign=github-union-find

MIT licence.
