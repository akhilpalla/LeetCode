class Solution(object):
    def minDeletion(self, s, k):
        from collections import Counter
        counts = sorted(Counter(s).values())
        d = max(0, len(counts) - k)
        return sum(counts[:d])