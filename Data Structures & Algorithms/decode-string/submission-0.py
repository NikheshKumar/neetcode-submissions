class Solution:
    def decodeString(self, s: str) -> str:

        res = ""
        string_stack = []
        count_stack = []
        k = 0

        for char in s:
            if char.isdigit():
                k = k*10 + int(char)
                
            elif char=="[":
                string_stack.append(res)
                count_stack.append(k)
                res = ""
                k = 0

            elif char=="]":
                prev = string_stack.pop()
                c = count_stack.pop()
                res = prev + res * c

            else:
                res += char


        return res

        