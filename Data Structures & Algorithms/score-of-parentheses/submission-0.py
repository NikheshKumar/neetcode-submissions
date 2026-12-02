class Solution:
    def scoreOfParentheses(self, s: str) -> int:

        stack=[0]
        for char in s:
            if char=="(":
                stack.append(0)

            else:
                temp = stack.pop()
                stack[-1] += 2*temp if temp else 1


        return stack[-1]
