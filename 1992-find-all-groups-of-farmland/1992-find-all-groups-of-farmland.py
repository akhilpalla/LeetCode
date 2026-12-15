class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        mirror = [[-1]*len(land[0]) for _ in range(len(land))]
        res = []
        for i in range(len(land)):
            for j in range(len(land[i])):
                if land[i][j] == 1:
                    top = mirror[i-1][j] if i > 0 else -1
                    left = mirror[i][j-1] if j > 0 else -1
                    if top == -1 and left == -1:
                        res.append([i,j])
                        mirror[i][j] = len(res)-1
                    else:
                        mirror[i][j] = max(top, left)

                    bottom = land[i+1][j] if i < len(land)-1 else 0
                    right  = land[i][j+1] if j < len(land[i])-1 else 0
                    if bottom == 0 and right == 0:
                        idx = mirror[i][j]
                        res[idx].extend([i,j])
        return res