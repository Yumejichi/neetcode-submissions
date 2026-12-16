class Solution:
    def countBits(self, n: int) -> List[int]:
        # dp

        dp = [0] * (n+1)

        for num in range(n+1):
            dp[num] = dp[num >> 1] + (num&1)
        return dp