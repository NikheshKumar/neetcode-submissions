class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        ans = []

        def dt(curr, i, total):
            if total==target:
                ans.append(curr.copy())
                return 

            if i>=len(nums) or total>target:
                return 

            curr.append(nums[i])
            dt(curr, i, total + nums[i])

            curr.pop()
            dt(curr, i+1, total)


        dt([], 0, 0)

        return ans
            


        