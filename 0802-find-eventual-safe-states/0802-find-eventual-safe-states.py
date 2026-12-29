class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        vis = set()
        res = []

        def dfs(node):
            if not graph[node]:
                return True
            if node in vis:
                return False
            vis.add(node)
            for n in graph[node]:
                if not dfs(n):
                    return False
            vis.remove(node)
            graph[node] = []
            return True

        for node in range(len(graph)):
            if dfs(node):
                res.append(node)
        return res
            