class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:

        curr = []

        def f(curr):
            if len(curr)==0:
                return [[]]

            perms = f(curr[1:])
            seen = set()
            res = []
            for p in perms:
                for i in range(len(p)+1):
                    new = p[:i] + [curr[0]] + p[i:]
                    t = tuple(new)
                    if t not in seen:
                        seen.add(t)
                        res.append(new)

            return res


        return f(nums)
        