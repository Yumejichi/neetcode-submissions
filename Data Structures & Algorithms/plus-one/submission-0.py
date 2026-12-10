class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        if not digits:
            return []
        res = []
        carryOver = 0
        if digits[-1] + 1 >= 10:
            carryOver = 1
            res.append(0)
        else:
            res.append(digits[-1] + 1)
        

        for i in range(len(digits)-2,-1,-1):
            print(digits[i],carryOver, res)
            curr = digits[i] + carryOver
            print(curr)
            if curr >= 10:
                res.append(curr - 10)
                carryOver = curr // 10
            else:
                res.append(curr)
                carryOver = 0
        if carryOver:
            res.append(carryOver)
        return res[::-1]

