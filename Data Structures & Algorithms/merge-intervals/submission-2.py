class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        new = sorted(intervals, key=lambda x:(x[0], x[1]))
        res = [new[0][:]]
        i = 1
        n = len(intervals)

        while i<n and res[-1][1] >= new[i][0]:
            res[-1][1] = max(res[-1][1], new[i][1])
            i += 1

        while i<n:
            res.append(new[i][:])
            i += 1
            while i<n and res[-1][1] >= new[i][0]:
                res[-1][1] = max(res[-1][1], new[i][1])
                i += 1


        return res
