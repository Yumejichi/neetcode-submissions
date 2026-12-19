class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask = 0xFFFFFFFF # represents 32 ones. It keeps only the lowest 32 bits.
        while b != 0:
            tmp = ((a & b) << 1) & mask
            a = (a ^ b) & mask # xor
            b = tmp # carry

        # 0x7FFFFFFF represents the largest positive signed 32-bit integer. It helps us recognize negative results.
        return a if a <= 0x7FFFFFFF else ~(a ^ mask)
