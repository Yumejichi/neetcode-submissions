class Solution:
    def myPow(self, x: float, n: int) -> float:
        

        def helper(num, exp):
            if num == 0:
                return 0
            if exp == 0:
                return 1
            res = helper(num, exp//2)
            res = res * res
            if exp % 2 != 0:
                return res * num
            return res


        res = helper(x, abs(n))
        return res if n >= 0 else 1 / res
