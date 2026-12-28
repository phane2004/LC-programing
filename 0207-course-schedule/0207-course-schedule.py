class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        pre = defaultdict(list)

        for course, p in prerequisites:
            pre[course].append(p)
        taken = set()
        def dfs(course):
            if not pre[course]:
                return True
            if course in taken:
                return False
            taken.add(course)
            for c in pre[course]:
                if not dfs(c):
                    return False
            pre[course] = []
            return True
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True