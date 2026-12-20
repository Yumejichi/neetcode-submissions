class Solution:
    def reverse(self, x: int) -> int:
        res = 0
        MAX = 2**31 - 1
        MIN = - 2 ** 31
        sign = -1 if x < 0 else 1
        x = abs(x)

        while x:
            digit = x % 10
            res = 10*res + digit
            x = x // 10
        if res < MIN or res > MAX:
            return 0
        return res if sign >= 0 else -res