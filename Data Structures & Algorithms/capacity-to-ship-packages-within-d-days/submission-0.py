class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:

        def valid_cap(n):
            d = 1
            curr = 0
            for w in weights:
                if curr + w > n:
                    d += 1
                    curr = 0
                curr += w
            return d <= days

        l = max(weights)
        r = sum(weights)

        while l<r:
            mid = (l+r)//2

            if valid_cap(mid):
                r = mid
            else:
                l = mid + 1

        return l
        