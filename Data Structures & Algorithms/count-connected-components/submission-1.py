class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = {i: [] for i in range(n)}
        for i, j in edges:
            adj[i].append(j)
            adj[j].append(i)

        count = 0
        visited = set()

        def dfs(c):
            visited.add(c)
            for nei in adj[c]:
                if nei not in visited:
                    dfs(nei)
        
        for i in range(n):
            if i not in visited:
                dfs(i)
                count += 1
        return count