class Solution:
    def findDuplicate(self, nums: List[int]) -> int:

        slow = fast = 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow==fast:
                break

        lil_fast = 0
        
        while slow != lil_fast:
            slow = nums[slow]
            lil_fast = nums[lil_fast]

        return lil_fast



        