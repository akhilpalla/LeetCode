class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        farthest_right = -1
        for i in range(n):
            if lights[i] > 0:
                farthest_right = max(farthest_right, i + lights[i])
            elif i <= farthest_right:
                lights[i] = -1
        farthest_left = n
        for i in range(n - 1, -1, -1):
            if lights[i] > 0:
                farthest_left = min(farthest_left, i - lights[i])
            elif i >= farthest_left:
                lights[i] = -1
        additional_bulbs = 0
        i = 0
        while i < n:
            if lights[i] == 0:
                additional_bulbs += 1
                i += 3   
            else:
                i += 1
        for i in range(n):
            if lights[i] == -1:
                lights[i] = 0
        return additional_bulbs