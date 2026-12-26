class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        row_seen = [set() for _ in range(len(board))]
        col_seen = [set() for _ in range(len(board[0]))]
        subgrid_seen = [[set() for _ in range(0,3)] for _ in range(0,3)]

        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == ".":
                    continue
                if (board[i][j] in row_seen[i]) or (board[i][j] in col_seen[j]) or (board[i][j] in subgrid_seen[i//3][j//3]):
                    return False
                else:
                    row_seen[i].add(board[i][j])
                    col_seen[j].add(board[i][j])
                    subgrid_seen[i//3][j//3].add(board[i][j])

        
        return True