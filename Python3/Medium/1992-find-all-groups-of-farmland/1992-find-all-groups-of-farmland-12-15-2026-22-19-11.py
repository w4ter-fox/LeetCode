class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        rows, cols = len(land), len(land[0])
        farmlands = []

        def dfs(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols or land[r][c] == 0:
                return (-1, -1)
            
            land[r][c] = 0
            r_down, c_down = dfs(r + 1, c)
            r_right, c_right = dfs(r, c + 1)

            return (max(r, r_down, r_right), max(c, c_down, c_right))

        for r in range(rows):
            for c in range(cols):
                if land[r][c] == 1:
                    r2, c2 = dfs(r, c)
                    farmlands.append([r, c, r2, c2])

        return farmlands