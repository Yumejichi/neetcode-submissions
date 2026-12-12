class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"
        m, n = len(num1), len(num2)
        arr = [0] * (m+n)

        for i in range(m-1,-1,-1):
            a = int(num1[i])
            for j in range(n-1,-1,-1):
                b = int(num2[j])
                arr[i+j+1] += a * b
        for i in range(m+n -1, 0, -1):
            arr[i-1] += arr[i] // 10
            arr[i] %= 10
        start_idx = 0 if arr[0] != 0 else 1
        return "".join(str(digit) for digit in arr[start_idx:])

