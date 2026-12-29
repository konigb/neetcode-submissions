# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        slow, fast = head, head.next
        count = 1
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            count += 1
        if fast == None: # odd
            count = count * 2 - 1
        else:
            count = count * 2
        if count == 1:
            return None

        target = count - n
        if count == 1:
            return None
        elif target == 0:
            return head.next
        
        curr = head
        prev = ListNode()

        for i in range(0, target):
            prev.next = curr
            curr = curr.next
            prev = prev.next
            
        prev.next = curr.next
    
        return head
        