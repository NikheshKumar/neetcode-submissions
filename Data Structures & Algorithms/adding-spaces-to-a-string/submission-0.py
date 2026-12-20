class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:
        l=0
        ans = []

        for i in spaces:
            ans.append(s[l:i])
            l = i

        if i < len(s):
            ans.append(s[l:len(s)])

        return " ".join(ans)

            

