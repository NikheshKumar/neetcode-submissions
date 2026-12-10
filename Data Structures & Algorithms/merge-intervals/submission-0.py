class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        new = sorted(intervals, key=lambda x:(x[0], x[1]))
        res = []

        for l,r in new:
            if res and res[-1][1] >= l:
                res[-1][1] = max(r, res[-1][1])
            else:
                res.append([l,r])

        return res
