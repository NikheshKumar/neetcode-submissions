class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        l = 0
        w = sum(1 for char in blocks[:k] if char=="W")
        ans = w

        for i in range(k,len(blocks)):
            if blocks[i-k]=="W":
                w -= 1
            if blocks[i]=="W":
                w += 1
            ans = min(ans, w)

        return ans