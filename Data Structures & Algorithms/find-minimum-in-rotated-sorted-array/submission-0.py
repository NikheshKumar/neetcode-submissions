class Solution:
    def findMin(self, nums: List[int]) -> int:

        ans = float("inf")

        for i in nums:
            ans = min(ans, i)

        return ans
        