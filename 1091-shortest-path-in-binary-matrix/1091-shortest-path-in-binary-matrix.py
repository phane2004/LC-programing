class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        if grid[0][0] == 1 or grid[-1][-1] == 1:
            return -1
        vis = set()
        vis.add((0, 0))
        n, m = len(grid), len(grid[0])
        q = [(0, 0, 1)]
        dir = [(0, 1), (1, 0), (-1, 0), (0, -1), (-1, -1), (1, -1), (-1, 1), (1, 1)]
        res = float('inf')
        while q:
            #print(q)
            r, c, steps = q.pop(0)
            if r == n - 1 and c == m - 1:
                res = min(res, steps)
                continue
            for dr, dc in dir:
                nr, nc = dr + r, dc + c
                if nr >= 0 and nr < n and nc >= 0 and nc < m:
                    if (nr, nc) not in vis:
                        if grid[nr][nc] == 0:
                            q.append((nr, nc, steps + 1))
                            vis.add((nr, nc))
        return res if res != float('inf') else -1