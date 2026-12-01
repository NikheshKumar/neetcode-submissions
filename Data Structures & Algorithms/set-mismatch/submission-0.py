class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:

        l = len(nums)
        seen = set()
        ans = []

        for n in nums:
            if n in seen:
                ans.append(n)
            else:
                seen.add(n)

        m = ans[0] + l*(l+1)//2 - sum(nums)

        ans.append(m)

        return ans
        
                
        