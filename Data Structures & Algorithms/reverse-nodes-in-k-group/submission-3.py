# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        curr = head
        count = 0

        while curr and count < k:
            curr = curr.next
            count += 1
        
        if count < k:
            return head
        
        newHead = self.reverse(head, curr)
        head.next = self.reverseKGroup(curr, k)
        
        return newHead


    def reverse(self, start: Optional[ListNode], end: Optional[ListNode]) -> Optional[ListNode]:
        if start is None or start.next is end:
            return start
        
        newHead = self.reverse(start.next, end)
        start.next.next = start
        start.next = None

        return newHead
