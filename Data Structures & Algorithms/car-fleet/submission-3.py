class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        comb = [(p,s) for p,s in zip(position, speed)]

        comb = sorted(comb, key=lambda x:(-x[0], x[1]))

        stack = []
        for p,s in comb:
            t = (target-p)/s
            stack.append(t)
            if len(stack) > 1 and stack[-1]<=stack[-2]:
                stack.pop()

        return len(stack)


        