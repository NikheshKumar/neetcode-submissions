class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:

        n = len(grid)
        seen = set()
        rep = None

        for rows in grid:
            for i in rows:
                if i in seen:
                    rep = i

                else:
                    seen.add(i)


        total = n * n * (n*n + 1)//2
        missing = total - sum(seen)
        return [rep, missing]

        