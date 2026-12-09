class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        row, col = len(grid), len(grid[0])
        visited = set()
        q = deque()

        for r in range(row):
            for c in range(col):
                if grid[r][c] == 0:
                    visited.add((r, c))
                    q.append((r, c))
        
        def spread(r, c):
            if (r < 0 or c < 0 or r == row or c == col or 
                (r, c) in visited or grid[r][c] == -1):
                return
            visited.add((r, c))
            q.append((r, c))

        path = 0
        while q:
            for i in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = path
                spread(r+1, c)
                spread(r-1, c)
                spread(r, c+1)
                spread(r, c-1)
            path += 1