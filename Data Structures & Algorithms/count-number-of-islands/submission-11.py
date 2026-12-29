class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        count = 0

        def rec(r, c):
            if (r < 0 or c < 0 or c >= len(grid[0]) or r >= len(grid)
                or grid[r][c] == "0" or (r, c) in visited):
                visited.add((r, c))
                return 
            if grid[r][c] == "1":
                visited.add((r, c))
                rec(r+1, c)
                rec(r-1, c)
                rec(r, c+1)
                rec(r, c-1)

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1" and (r, c) not in visited:
                    rec(r, c)
                    count += 1

        return count