class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:

        res = []
        curr = []

        def dt(i):
            if len(curr)==k:
                res.append(curr.copy())
                return

            if i>n:
                return 

            curr.append(i)
            dt(i+1)

            curr.pop()
            dt(i+1)

        dt(1)
        return res

        