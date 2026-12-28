class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        def recursive(curr):
            if not curr:
                return [[]]

            perms = recursive(curr[1:])
            res = []

            for p in perms:
                for i in range(len(p)+1):
                    new = p.copy()
                    new.insert(i, curr[0])
                    res.append(new)

            return res

        
        res = recursive(nums)
        return res
