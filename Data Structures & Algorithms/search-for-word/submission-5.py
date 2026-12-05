class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        def search(row, col, i):
            if i == len(word):
                return True
            if row >= len(board) or col >= len(board[0]) or row < 0 or col < 0:
                return False
            if board[row][col] != word[i]:
                return False

            tmp = board[row][col]
            board[row][col] = '#' # mark visited
            res = (search(row - 1, col, i +1) or 
            search(row + 1, col, i + 1) or 
            search(row, col + 1, i + 1) or 
            search(row, col - 1, i + 1))

            board[row][col] = tmp
            return res

        for r in range(len(board)):
            for c in range(len(board[0])):
                if search(r, c, 0):                        
                    return True
        return False