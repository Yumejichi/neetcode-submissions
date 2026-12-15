class Solution:
    def hammingWeight(self, n: int) -> int:
        ones = 0
        
        while n:
            digit = n % 2
            if digit == 1:
                ones += 1
            n = n // 2
        return ones