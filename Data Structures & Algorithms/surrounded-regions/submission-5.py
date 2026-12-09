class Solution:
    def solve(self, board: List[List[str]]) -> None:
        row, col = len(board), len(board[0])
        q = deque()
        seen = set()

        def add(r, c):
            if board[r][c] == 'O' and (r, c) not in seen:
                seen.add((r, c))
                q.append((r, c))

        for r in range(row):
            add(r, 0)
            add(r, col - 1)
        for c in range(col):
            add(0, c)
            add(row - 1, c)

        while q:
            r, c = q.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < row and 0 <= nc < col:
                    add(nr, nc)
        
        for r in range(row):
            for c in range(col):
                if board[r][c] == 'O' and (r, c) not in seen:
                    board[r][c] = 'X'