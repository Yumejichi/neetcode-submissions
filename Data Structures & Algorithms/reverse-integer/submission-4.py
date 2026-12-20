class Solution:
    def reverse(self, x: int) -> int:
        res = 0
        MAX = 2**31 - 1
        MIN = - 2 ** 31

        if x == MIN:
            return 0
        sign = -1 if x < 0 else 1
        x = abs(x)

        while x:
            digit = x % 10
            if res > MAX // 10 or (res == MAX // 10 and digit > MAX % 10):
                return 0

            res = 10*res + digit
            x = x // 10
        return res if sign >= 0 else -res