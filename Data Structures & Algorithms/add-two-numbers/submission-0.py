# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = node = ListNode(0)

        s = 0
        c = 0

        while l1 and l2:
            s = l1.val + l2.val + c
            c = s//10
            r = s%10
            node.next = ListNode(r, None)
            node = node.next
            l1 = l1.next
            l2 = l2.next
        
        while l1:
            s = l1.val + c
            c = s//10
            r = s%10
            node.next = ListNode(r, None)
            node = node.next
            l1 = l1.next
        
        while l2:
            s = l2.val + c
            c = s//10
            r = s%10
            node.next = ListNode(r, None)
            node = node.next
            l2 = l2.next
        
        if c:
            node.next = ListNode(c, None)
        
        return dummy.next
        