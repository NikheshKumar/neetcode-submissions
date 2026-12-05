class Solution:
    def maxArea(self, heights: List[int]) -> int:

        ans = -float("inf")

        n = len(heights)
        l = 0
        r = n-1

        while l<r:
            h = min(heights[l], heights[r])
            w = r-l
            ans = max(ans, h*w)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

        return ans
        