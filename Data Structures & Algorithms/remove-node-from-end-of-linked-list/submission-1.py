# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        # optimal, no extra space

        curr = head
        length = 0

        # get length of linked list
        while curr:
            length += 1
            curr = curr.next

        # calcualte the index of the node that must be removed
        rem = length - n

        if rem == 0:
            return head.next

        tmp = head
        cnt = 0

        while cnt < rem - 1: # until we reach right before the wanted node
            tmp = tmp.next
            cnt += 1

        tmp.next = tmp.next.next

        return head

        
