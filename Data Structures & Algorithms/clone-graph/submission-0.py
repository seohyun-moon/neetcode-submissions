"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        res = {}

        def dfs(curr):
            if not curr:
                return None
            if curr in res:
                return res[curr]
            copy = Node(curr.val)
            res[curr] = copy
            for c in curr.neighbors:
                copy.neighbors.append(dfs(c))
            return copy
        return dfs(node)