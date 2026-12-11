class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if n-1 != len(edges):
            return False
        
        connected = {i: [] for i in range(n)}
        visited = set()

        for i, j in edges:
            connected[i].append(j)
            connected[j].append(i)

        def dfs(node, parent):
            if node in visited:
                return False
            visited.add(node)
            for nei in connected[node]:
                if nei == parent:
                    continue
                if not dfs(nei, node):
                    return False
            return True
        
        return dfs(0, -1) and len(visited) == n
            