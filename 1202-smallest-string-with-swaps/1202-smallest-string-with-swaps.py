class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for i, j in pairs:
            ri, rj = find(i), find(j)
            if ri != rj:
                parent[max(ri, rj)] = min(ri, rj)

        groups = {}
        for i in range(len(s)):
            groups.setdefault(find(i), []).append(i)

        out = list(s)

        for members in groups.values():
            letters = sorted(s[i] for i in members)
            for i, c in zip(members, letters):
                out[i] = c

        return "".join(out)