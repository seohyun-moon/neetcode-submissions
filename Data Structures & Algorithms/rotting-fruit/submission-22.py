class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row, col = len(grid), len(grid[0])
        fresh = 0
        visited = set()
        q = deque()
        minute = -1

        for r in range(row):
            for c in range(col):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    q.append((r, c))
                    visited.add((r, c))
        if fresh == 0:
            return 0

        def rotten(r, c):
            nonlocal fresh
            if (r < 0 or c < 0 or r >= row or c >= col
                or grid[r][c] == 0 or (r, c) in visited):
                return
            grid[r][c] = 2
            visited.add((r, c))
            q.append((r, c))
            fresh -= 1

        while q:
            for i in range(len(q)):
                r, c = q.popleft()
                rotten(r+1, c)
                rotten(r-1, c)
                rotten(r, c+1)
                rotten(r, c-1)
            minute += 1
        
        if fresh > 0:
            return -1
        else:
            return minute