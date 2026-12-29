class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

        res = []
        cols = set()
        nd = set()
        pd = set()

        arr = [["."] * n for _ in range(n)]

        def bt(r):
            if r==n:
                res.append(["".join(row) for row in arr])
                return 

            for c in range(n):
                if c in cols or (r+c) in pd or (r-c) in nd:
                    continue
                else:
                    cols.add(c)
                    pd.add(r+c)
                    nd.add(r-c)
                    arr[r][c] = "Q"

                    bt(r+1)

                    cols.remove(c)
                    pd.remove(r+c)
                    nd.remove(r-c)
                    arr[r][c] = "."


        bt(0)
        return res