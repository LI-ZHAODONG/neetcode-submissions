class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in board:
            set_row = set()
            for j in i:
                if j in set_row and j != '.':
                    return False
                set_row.add(j)

        for i in range(len(board)):
            set_col = set()
            for j in range(len(board)):
                if board[j][i] in set_col and board[j][i] != '.':
                    return False
                set_col.add(board[j][i])
        
        for y in range(0, 9, 3):
            for x in range(0, 9, 3):
                set_box = set()
                for i in range(y, y + 3, 1):
                    for j in range(x, x + 3, 1):
                        if board[i][j] in set_box and board[i][j] != '.':
                            return False
                        set_box.add(board[i][j])
        return True
