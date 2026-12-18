class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:

        l = 0
        r = 0

        new = []

        while l<len(nums1) and r<len(nums2):
            x1,y1 = nums1[l]
            x2,y2 = nums2[r]
            if x1==x2:
                new.append([x1, y1+y2])
                l += 1
                r += 1
            elif x1<x2:
                new.append([x1,y1])
                l += 1
            else:
                new.append([x2,y2])
                r += 1

        while l < len(nums1):
            new.append(nums1[l])
            l += 1

        while r < len(nums2):
            new.append(nums2[r])
            r += 1


        return new

            
        