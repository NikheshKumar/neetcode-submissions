class Solution:
    def minLength(self, s: str) -> int:
        stack = []

        for char in s:
            stack.append(char)
            while stack and (stack[-2:]==["A", "B"] or stack[-2:]==["C","D"]):
                stack.pop()
                stack.pop()

        
        return len(stack)
