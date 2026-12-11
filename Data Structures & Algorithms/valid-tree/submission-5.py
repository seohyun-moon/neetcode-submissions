class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if n-1 != len(edges):
            return False
        
        connected = {i: [] for i in range(n)}
        visited = set()

        for i, j in edges:
            connected[i].append(j)
            connected[j].append(i)

        def dfs(i, prev):
            if i in visited:
                return False
            visited.add(i)
            for j in connected[i]:
                if j == prev:
                    continue
                if not dfs(j, i):
                    return False
            return True
        
        return dfs(0, -1) and len(visited) == n