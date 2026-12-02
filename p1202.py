from collections import defaultdict
from itertools import chain
import numpy as np


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        a, b = np.fromiter(chain.from_iterable(pairs), int, 2 * len(pairs)).reshape(-1, 2).T
        group = np.arange(n)  # group[i]: the root of i's group, the smallest index known to be in it
        while True:
            lo, hi = np.minimum(group[a], group[b]), np.maximum(group[a], group[b])  # the two roots of every pair
            if (lo == hi).all():
                break
            np.minimum.at(group, hi, lo)  # the larger root joins the smaller one
            while (group != (root := group[group])).any():  # everybody points at the new root
                group = root

        codes = np.frombuffer(s.encode(), np.uint8)  # the letters as numbers
        result = np.empty(n, np.uint8)
        places = np.argsort(group, kind='stable')  # positions, group by group, from left to right
        result[places] = np.sort(group * 256 + codes) % 256  # letters, group by group, in increasing order
        return result.tobytes().decode()
    
class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        parent = self.parent
        while parent[x] != x:
            parent[x] = x = parent[parent[x]]
        return x

    def union(self, x: int, y: int) -> None:
        x, y = self.find(x), self.find(y)
        if x == y:
            return
        if self.rank[x] < self.rank[y]:
            x, y = y, x
        self.parent[y] = x  # lower tree goes under the higher one
        if self.rank[x] == self.rank[y]:
            self.rank[x] += 1


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        dsu = DSU(len(s))
        for x, y in pairs:
            dsu.union(x, y)

        root = list(map(dsu.find, range(len(s))))  # root[i]: the root of i's group
        letters = defaultdict(list)  # letters[root]: the letters of its group
        for r, ch in zip(root, s):
            letters[r].append(ch)
        for chars in letters.values():
            chars.sort(reverse=True)  # the smallest letter ends on top
        return ''.join(letters[r].pop() for r in root)