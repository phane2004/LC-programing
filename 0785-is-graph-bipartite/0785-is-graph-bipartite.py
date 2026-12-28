class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        n = len(graph)
        col = [0] * n
        q = deque()
        for i in range(n):
            if col[i]   == 0:
                col[i] = 1
                q.append(i)
            while q:
                node = q.popleft()
                for nei in graph[node]:
                    if col[nei] == 0:
                        col[nei] -= col[node]
                        q.append(nei)
                    elif col[nei] == col[node]:
                        return False
        return True