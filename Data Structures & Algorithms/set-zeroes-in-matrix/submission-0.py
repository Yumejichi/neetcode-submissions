class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ROWS, COLS = len(matrix), len(matrix[0])

        zeros = []
        
        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0:
                    zeros.append((r, c))
        for r, c in zeros:
            for row in range(ROWS):
                matrix[row][c] = 0
            for col in range(COLS):
                matrix[r][col] = 0
        