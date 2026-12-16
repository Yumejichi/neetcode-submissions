class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []

        def helper(number):
            count = 0
            while number:
                count += number & 1
                number = number >> 1
            return count


        for num in range(n+1):
            res.append(helper(num))
        return res