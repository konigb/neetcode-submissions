# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        l = dummy
        r = head
        count = 0
        while r:
            count += 1
            if count == k:
                new_l = l.next
                self.reverse(l,r)
                l = new_l
                r = new_l.next
                count = 0
            else:
                r = r.next
        return dummy.next



    def reverse(self, l: Optional[ListNode], r: Optional[ListNode]):
        end = r.next
        prev = end
        curr = l.next
        while curr != end:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp
        l.next = prev