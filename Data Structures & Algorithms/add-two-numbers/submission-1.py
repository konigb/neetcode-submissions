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
        while l1 or l2 or c:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0  

            # addition
            s = v1 + v2 + c
            c = s//10
            r = s%10

            node.next = ListNode(r, None)
            node = node.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        return dummy.next

