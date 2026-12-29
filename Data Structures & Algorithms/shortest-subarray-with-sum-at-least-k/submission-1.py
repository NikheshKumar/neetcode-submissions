class Solution:
    def shortestSubarray(self, nums: List[int], k: int) -> int:

        curr_sum = 0
        q = deque()
        res = float('inf')

        for r in range(len(nums)):
            curr_sum += nums[r]

            if curr_sum >= k:
                res = min(r+1, res) 

            while q and curr_sum - q[0][0]>=k:
                prefix_sum, end = q.popleft()
                res = min(r-end, res)

            while q and q[-1][0] > curr_sum:
                q.pop()

            q.append((curr_sum, r))


        return res if res!=float("inf") else -1