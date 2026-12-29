class Solution:
    def __init__(self):
        from collections import defaultdict
        self.tab = {}
        self.edges = defaultdict(list)
    def findMax(self, mask, indeg, i, score):
        n = len(mask)
        if sum(mask) == 0:
            return 0
        if (mask, indeg, i) in self.tab:
            return self.tab[(mask, indeg, i)]
        arr = [j for j in range(n) if mask[j] == 1 and indeg[j] == 0]
        ans = 0
        for x in arr:
            submask = list(mask)
            subdeg = list(indeg)
            submask[x] -= 1
            for z in self.edges[x]:
                subdeg[z] -= 1
            ans = max(ans, score[x] * i + self.findMax(tuple(submask), tuple(subdeg), i + 1, score))
        self.tab[(mask, indeg, i)] = ans
        return ans
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        if not edges:
            score = sorted(score)
            return sum(x * y for x, y in zip(score, range(1, n + 1)))
        indeg = [0] * n
        for u, v in edges:
            self.edges[u].append(v)
            indeg[v] += 1
        mask = tuple([1] * n)
        return self.findMax(mask, tuple(indeg), 1, score)