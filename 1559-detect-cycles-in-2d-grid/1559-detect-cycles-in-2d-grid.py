class Solution:
    def containsCycle(self, grid: list[list[str]]) -> bool:
        n, m = len(grid), len(grid[0])
        vis = [False] * (m * n)
        dir = ((0, -1), (0, 1), (-1, 0), (1, 0))
        
        def dfs(r, c, pr, pc):
            vis[r * m + c] = True

            for dr, dc in dir:
                nr, nc = r + dr, c + dc

                if(nr, nc) != (pr, pc):
                    if 0 <= nr < n and 0 <= nc < m:
                        if grid[nr][nc] == grid[r][c]:
                            if vis[nr * m + nc] or dfs(nr, nc, r, c):
                                return True
            return False
        return any(not vis[i] and dfs(i // m, i % m, -1, -1) for i in range(m * n))
        