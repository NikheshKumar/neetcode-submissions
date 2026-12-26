class Solution:
    def longestEqualSubarray(self, nums: List[int], k: int) -> int:
        positions = defaultdict(list)

        for i, n in enumerate(nums):
            positions[n].append(i)

        ans = 0

        for p in positions.values():
            l = 0
            for i in range(len(p)):
                while p[i]-p[l]-(i-l)>k:
                    l+=1
                ans = max(ans, i-l+1)
        
        return ans
