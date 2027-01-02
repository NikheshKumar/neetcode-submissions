class Solution:
    def mincostTickets(self, days: List[int], costs: List[int]) -> int:

        dp = [0]*(days[-1]+1)
        days_set = set(days)

        for d in range(1,len(dp)):
            if d in days_set:
                a = dp[d-1] + costs[0]
                b = dp[max(0,d-7)] + costs[1]
                c = dp[max(0, d-30)] + costs[2] 
                dp[d] = min(a,b,c)
            else:
                dp[d]=dp[d-1]

        return dp[days[-1]]
               