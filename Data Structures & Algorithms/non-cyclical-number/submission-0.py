class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        num = n

        while True:
            curr = 0
            while num:
                print(num)
                digit = num % 10
                num = num // 10
                curr += digit * digit
            if curr == 1:
                return True
            if curr in seen:
                return False
            seen.add(curr)
            num = curr
                
