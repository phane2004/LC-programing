class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        pre = defaultdict(list)
        res = []
        taken = set()
        path = set()
        for c, p in prerequisites:
            pre[c].append(p)

        def dfs(c):
            if c in path:
                return False
            if c in taken:
                return True
            taken.add(c)
            path.add(c)
            for p in pre[c]:
                if not dfs(p):
                    return False
            path.remove(c)
            res.append(c)
            return True

        for cou in range(numCourses):
            if not dfs(cou):
                return []
        
        #print(res)
        return res