class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        
        
        def stringToInt(s):
            res = 0
            digit = 1
            for i in range(len(s)-1, -1, -1):
                char = ord(s[i]) - ord("0")
                res += digit * char
                digit *= 10
            return res
        def intToString(num):
            res = ""
            if num == 0:
                return chr(ord("0"))
            while num:
                curr = num % 10
                num = num // 10
                res = chr(curr+ord("0")) + res
            return res
        

        res = stringToInt(num1) * stringToInt(num2)
        return intToString(res)