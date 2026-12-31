class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:

        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        em = []

        for r in range(9):
            for c in range(9):
                if board[r][c]==".":
                    em.append((r,c))
                else:
                    n = board[r][c]
                    rows[r].add(n)
                    cols[c].add(n)
                    boxes[(r//3)*3 + c//3].add(n)


        def dfs(i):
            if i==len(em):
                return True

            r,c = em[i]
            b = 3*(r//3) + c//3

            for n in "123456789":
                if n in rows[r] or n in cols[c] or n in boxes[b]:
                    continue

                board[r][c]=n
                rows[r].add(n)
                cols[c].add(n)
                boxes[b].add(n)

                if dfs(i+1):
                    return True

                rows[r].remove(n)
                cols[c].remove(n)
                boxes[b].remove(n)


            board[r][c]="."
            return False

        dfs(0)


        
