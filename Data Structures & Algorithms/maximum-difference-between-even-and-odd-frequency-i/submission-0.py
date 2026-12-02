class Solution:
    def maxDifference(self, s: str) -> int:

        count = Counter(s)
        even = float("inf")
        odd = -float("inf")

        for char, freq in count.items():
            if freq%2 == 0:
                even = min(even, freq)
            if freq%2 == 1:
                odd = max(odd, freq)

        ans = odd - even
        return ans
        