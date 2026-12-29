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

        target = count - n - 1
        if count == 1:
            return None
        elif target < 0:
            return head.next
        
        node = head
        for i in range(0, target):
            node = node.next

        temp = node.next.next
        node.next = temp
    
        return head
        