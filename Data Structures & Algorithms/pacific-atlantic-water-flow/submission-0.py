class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        pacific, atlantic = set(), set()
        m, n = len(heights), len(heights[0])

        def dfs(r, c, seen, p):
            if r<0 or c<0 or r>=m or c>=n:
                return 

            if (r,c) in seen:
                return

            if heights[r][c] < p:
                return 

            seen.add((r,c))

            for dr, dc in ((1,0), (-1,0), (0,1), (0,-1)):
                dfs(r+dr, c+dc, seen, heights[r][c])

        for r in range(m):
            dfs(r,0, pacific, heights[r][0])
            dfs(r, n-1, atlantic, heights[r][n-1])
        
        for c in range(n):
            dfs(0,c, pacific, heights[0][c])
            dfs(m-1, c, atlantic, heights[m-1][c])

        res = [list(ele) for ele in pacific & atlantic]

        return res



        
        