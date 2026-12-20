class Solution:
    def largestLocal(self, grid: List[List[int]]) -> List[List[int]]:
        m = len(grid)
        n = len(grid[0])

        new = [[0 for i in range(n-2)] for _ in range(m-2)]

        for i in range(m-2):
            for j in range(n-2):
                for k in range(i,i+3):
                    for l in range(j, j+3):
                        new[i][j] = max(new[i][j], grid[k][l])


        return new

