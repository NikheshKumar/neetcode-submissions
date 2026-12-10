class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        n = len(temperatures)
        res = [0]*n
        stack = []

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][1]:
                i_hat, t_hat = stack.pop()
                res[i_hat] = (i-i_hat)

            else:
                stack.append((i,t)) 


        return res


        