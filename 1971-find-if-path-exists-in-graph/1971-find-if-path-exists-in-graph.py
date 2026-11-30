class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        if source == destination:
            return True
        graph = defaultdict(list)
        vis = {source}
        for par, child in edges:
            graph[par].append(child)
            graph[child].append(par)
        q = deque([source])
        #print(graph)
        while q:
            node = q.popleft()
            for nei in graph[node]:
                if nei == destination:
                    return True
                if nei not in vis:
                    q.append(nei)
                    vis.add(nei)
        return False