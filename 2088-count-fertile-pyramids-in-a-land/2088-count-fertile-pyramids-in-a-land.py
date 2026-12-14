class Solution:
    def countPyramids(self, grid):
        m, n, count = len(grid), len(grid[0]), 0

        @lru_cache(None)
        def function(i,j,h):
            if grid[i][j] == 1 and 0 <= i+h < m and j > 0 and j+1 < n and grid[i+h][j] == 1:
                return min(function(i+h,j-1,h),function(i+h,j+1,h)) + 1

            return grid[i][j]

        for i in range(m):
            for j in range(n):
                count += max(0,function(i,j,1)-1) + max(0,function(i,j,-1)-1)

        return count 