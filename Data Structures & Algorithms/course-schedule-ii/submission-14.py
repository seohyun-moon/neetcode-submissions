class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []
        visited = set()
        path = set()
        preMap = defaultdict(list)

        for c, p in prerequisites:
            preMap[c].append(p)

        def dfs(c):
            if c in path:
                return False
            if c in visited:
                return True
            path.add(c)
            #preMap[c].remove(pre)
            for p in preMap[c]:
                if not dfs(p):
                    return False
            visited.add(c)
            path.remove(c)
            res.append(c)
            return True

        for c in range(numCourses):
            if not dfs(c):
                return []
        return res