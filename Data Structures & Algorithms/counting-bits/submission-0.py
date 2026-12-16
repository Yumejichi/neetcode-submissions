class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []

        def helper(number):
            count = 0
            while number:
                digit = number % 2
                number = number // 2
                if digit == 1:
                    count += 1
            return count


        for num in range(n+1):
            res.append(helper(num))
        return res