class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check row
        for r in board:
            check = defaultdict(int)
            for i in r:
                if i ==".":
                    continue
                check[i] += 1
                if check[i] > 1:
                    return False

        # check column
        for c in range(len(board)):
            check = defaultdict(int)
            for r in range(len(board)):
                if board[r][c] ==".":
                    continue
                check[board[r][c]] += 1
                if check[board[r][c]] > 1:
                    return False

        # check the boxes
        for b in range(0, 3):
            for c in range(0, 3):
                check = defaultdict(int)
                for i in range(b*3, b*3+3):
                    for j in range(c*3, c*3+3):
                        if board[i][j] ==".":
                            continue
                        check[board[i][j]] += 1
                        if check[board[i][j]] > 1:
                            return False
        return True

                