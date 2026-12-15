class Solution:
    def integerBreak(self, n: int) -> int:

        dp = [1] * (n+1)

        for i in range(2,n+1):
            for j in range(1,i):
                dp[i] = max( dp[i], (i-j) * max(j, dp[j]) ) 

        
        return dp[n]
        