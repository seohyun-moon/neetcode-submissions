class Solution:
    def nearestExit(self, maze: List[List[str]], entrance: List[int]) -> int:
        rows, cols = len(maze), len(maze[0])
        visited = set()
        visited.add((entrance[0], entrance[1]))
        queue = deque()
        queue.append((entrance[0], entrance[1], 0))

        while queue:
            r, c, walk = queue.popleft()
            for m, n in [[1, 0], [0, 1], [-1, 0], [0, -1]]:
                if r+m < 0 or c+n < 0 or r+m == rows or c+n == cols:
                    if [r, c] != entrance:
                        return walk
                    continue
                elif maze[r+m][c+n] == '+' or (r+m, c+n) in visited:
                    continue
                visited.add((r+m, c+n))
                queue.append((r+m, c+n, walk + 1))

        return -1