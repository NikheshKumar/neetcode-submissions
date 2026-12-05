# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        dummy = ListNode(0, head)

        k=0
        curr = head
        while curr:
            curr = curr.next
            k += 1

        

        i=0
        prev = dummy
        while i<k:
            if i==k-n:
                prev.next = prev.next.next
                break
            else:
                prev = prev.next
            i += 1

        return dummy.next
        