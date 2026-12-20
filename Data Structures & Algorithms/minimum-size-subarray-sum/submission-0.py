class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        l = 0
        curr = 0
        ans = float("inf")

        for i in range(len(nums)):
            curr += nums[i]
            while curr >= target:
                curr -= nums[l]
                ans = min(i-l+1, ans)
                l += 1
            

        return ans if ans!=float("inf") else 0



        