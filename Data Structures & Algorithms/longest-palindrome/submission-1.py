class Solution:
    def longestPalindrome(self, s: str) -> int:

        count = Counter(s)

        tot = 0
        mask = False
        for char, f in count.items():
            tot += (f//2) * 2
            if f%2 == 1:
                mask = True

        return tot + 1 if mask else tot

        