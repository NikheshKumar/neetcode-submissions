class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort(reverse=True)

        l = 0
        r = len(people)-1
        count = 0

        while l<=r:
            
            count += 1
            if l<=r and people[r] + people[l] <= limit:
                r -= 1
            l += 1


        return count