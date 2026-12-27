class Solution:
    def minCost(self, n: int, roads: List[List[int]], appleCost: List[int], k: int) -> List[int]:
        adj = [[] for _ in range(n)]
        for a, b, cost in roads:
            adj[a-1].append((b-1, cost))
            adj[b-1].append((a-1, cost))
        answer = [0]*n
        h = [(cost, i) for i, cost in enumerate(appleCost)]
        heapify(h)
        remain = n
        while remain > 0:
            cost, i = heappop(h)
            if answer[i] != 0:
                continue
            answer[i] = cost
            remain -= 1
            for j, weight in adj[i]:
                heappush(h, (cost + (k+1)*weight, j))
        return answer