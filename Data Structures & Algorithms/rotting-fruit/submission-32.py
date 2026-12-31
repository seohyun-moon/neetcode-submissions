class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        seen = set()
        queue = deque()
        orange = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    seen.add((r, c))
                    queue.append((r, c))
                elif grid[r][c] == 1:
                    orange += 1
        minutes = 0

        while queue and orange > 0:
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for m, n in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                    if (r + m < 0 or c + n < 0 or (r+m) == rows
                        or (c+n) == cols or (r+m, c+n) in seen or grid[r+m][c+n] != 1):
                        continue
                    seen.add((r+m, c+n))
                    queue.append((r+m, c+n))
                    orange -= 1
            minutes += 1
        
        return minutes if orange == 0 else -1
