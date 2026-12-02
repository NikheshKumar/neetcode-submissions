class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for ast in asteroids:
            while stack and stack[-1]>0 and ast<0:
                if stack[-1] > -ast:
                    ast = 0
                    break
                elif stack[-1] == -ast:
                    ast = 0
                    stack.pop()
                    break
                else:
                    stack.pop()

            if ast!=0:
                stack.append(ast)

        return stack
                   