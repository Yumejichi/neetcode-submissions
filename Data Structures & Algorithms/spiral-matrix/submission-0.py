class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:

        m = len(matrix)
        n = len(matrix[0])
       # res = [0] * (m*n)

        top, bottom = 0, m - 1
        left, right = 0, n - 1
        res = []

        while top <= bottom and left <= right:
            #left to roght:
            for c in range(left, right+1):
                res.append(matrix[top][c])
            # top to bottom
            for r in range(top+1, bottom+1):
                res.append(matrix[r][right])
            # right to left
            if top < bottom:

                for c in range(right-1, left-1,-1):
                    res.append(matrix[bottom][c])
            # bottom to top
            if left < right:
                for r in range(bottom-1, top,-1):
                    res.append(matrix[r][left])

            top += 1
            left += 1
            bottom -= 1
            right -=1


        return res