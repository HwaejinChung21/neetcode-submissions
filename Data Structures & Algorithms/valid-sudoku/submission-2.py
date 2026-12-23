class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = len(board)
        cols = len(board[0])

        # check rows
        for r in range(rows):
            rowSet = set()

            for c in range(cols):
                if board[r][c] == ".":
                    continue

                if board[r][c] in rowSet:
                    return False
                
                rowSet.add(board[r][c])
            
        # check columns
        for r in range(rows):
            colSet = set()

            for c in range(cols):
                if board[c][r] == ".":
                    continue

                if board[c][r] in colSet:
                    return False
                
                colSet.add(board[c][r])

        # check grids
        starts = [
            (0, 0), (0, 3), (0, 6),
            (3, 0), (3, 3), (3, 6),
            (6, 0), (6, 3), (6, 6),
        ]

        for i, j in starts:
            gridSet = set()

            for r in range(i, i + 3):
                for c in range(j, j + 3):
                    if board[r][c] == ".":
                        continue

                    if board[r][c] in gridSet:
                        return False

                    gridSet.add(board[r][c])
        
        return True

