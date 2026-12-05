class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = len(board)
        cols = len(board[0])

        for i in range(rows):
            for j in range(cols):
                
                if board[i][j] != ".":
                    num = board[i][j]
                    for col in range (j+1, cols):
                        if num == board[i][col]:
                            return False
                    for row in range(i+1, rows):
                        if num == board[row][j]:
                            return False
                    block_row = (i//3) * 3
                    block_col = (j//3) * 3

                    for row_step in range(block_row, block_row+3):
                        for col_step in range(block_col,block_col+3):
                            if (row_step, col_step) != (i,j):
                                if board[row_step][col_step] == board[i][j]:
                                    return False
        return True

                        





        