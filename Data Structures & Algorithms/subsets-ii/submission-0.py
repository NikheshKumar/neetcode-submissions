class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:


        nums.sort()
        
        def recursive(curr):
            if len(curr)==0:
                return [()]

            subsets = recursive(curr[1:])
            res = set()

            for s in subsets:
                res.add(s)
                res.add(tuple(sorted(s + (curr[0],))))

            return res


        return [list(s) for s in recursive(nums)]
        