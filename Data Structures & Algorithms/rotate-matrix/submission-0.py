class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        rotated = [[0] * n for _ in range(n)]

        for r in range(n):
            for c in range(n):
                new_r, new_c = c, n-1-r
                rotated[new_r][new_c] = matrix[r][c]
        
        for i in range(n):
            for j in range(n):
                matrix[i][j] = rotated[i][j]