class Solution:
    def validateStackSequences(self, pushed: List[int], popped: List[int]) -> bool:
        
        stack = []
        i = 0
        for n in pushed:
            stack.append(n)
            while stack:
                if i<len(popped) and stack[-1]==popped[i]:
                    stack.pop()
                    i += 1
                else:
                    break


        return len(stack)==0


