class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        res = []
        curr = []

        def dt(z):
            if z>=len(nums):
                res.append(curr.copy())
                return

            curr.append(nums[z])
            dt(z+1)

            curr.pop()
            dt(z+1)
            
        
        dt(0)

        return res



        