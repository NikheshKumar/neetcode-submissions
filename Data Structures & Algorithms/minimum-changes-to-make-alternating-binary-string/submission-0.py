class Solution:
    def minOperations(self, s: str) -> int:

        count = 0
        for i, char in enumerate(s):
            if i%2 and char!="0":
                count += 1
            elif i%2==0 and char!="1":
                count += 1

        return min(count, len(s)-count)



        