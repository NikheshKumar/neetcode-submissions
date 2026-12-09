class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums)==1:
            return nums[0]

        def f(arr):
            n = len(arr)
            dp = [0] * (n+1)

            for i in range(1,n+1):
                dp[i] = max(dp[i-1], arr[i-1] + dp[i-2])

                
            return dp[n]


        return max(f(nums[:-1]), f(nums[1:]))
        