class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        for i, j, j1 in times:
            graph[i].append((j, j1))
        #print(graph)

        q = []
        heapq.heappush(q, (0, k))
        res = 0
        vis = set()

        while q:
            #print(dist)
            #print(q, vis)
            cost, node = heapq.heappop(q)
            if node in vis:
                continue
            if cost > res:
                res = cost
            vis.add(node)
            for ch, wei in graph[node]:
                p = wei + cost
                heapq.heappush(q, (p, ch))

        return res if len(vis) == n else -1