class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ROWS, COLS = len(matrix), len(matrix[0])

        rows = [False] * ROWS
        cols = [False] * COLS

        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0:
                    rows[r] = cols[c] = True
        
        for r in range(ROWS):
            for c in range(COLS):
                if rows[r] == True or cols[c] == True:
                    matrix[r][c] = 0
