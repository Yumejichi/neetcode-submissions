class Solution:
    def isHappy(self, n: int) -> bool:
        def sumOfSquares(num):
            total = 0
            while num:
                digit = num % 10
                total += digit * digit
                num //= 10
            return total

        slow, fast = n, n
        while True:
            slow = sumOfSquares(slow)
            fast = sumOfSquares(sumOfSquares(fast))
            if fast == 1:
                return True
            if slow == fast:
                return False

