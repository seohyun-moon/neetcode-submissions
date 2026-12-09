class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        minute = -1
        fresh = 0
        rotten = deque()
        visited = set()
        row, col = len(grid), len(grid[0])

        for r in range(row):
            for c in range(col):
                if grid[r][c] == 2:
                    rotten.append((r, c))
                    visited.add((r, c))
                if grid[r][c] == 1:
                    fresh += 1
        if fresh == 0:
            return 0
            
        def rot(r, c):
            nonlocal fresh
            if (r < 0 or c < 0 or r >= row or c>= col
                or (r, c) in visited or grid[r][c] == 0):
                return
            rotten.append((r, c))
            visited.add((r, c))
            fresh -= 1
        

        while rotten:
            for i in range(len(rotten)):
                r, c = rotten.popleft()
                rot(r+1, c)
                rot(r-1, c)
                rot(r, c+1)
                rot(r, c-1)
            minute += 1

        return minute if fresh == 0 else -1