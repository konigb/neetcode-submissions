# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # deep copy of original
        node = head
        head_r = ListNode()
        cpy_head = head_r
        while node:
            cpy_head.next = ListNode(node.val)
            node = node.next
            cpy_head = cpy_head.next


        # reverse
        prev = None
        temp = None
        curr = head_r.next
        size = 0
        while curr:
            temp = curr.next
            curr.next = prev

            prev = curr
            curr = temp
            size += 1
        limit = size//2

        head_r = prev

        for i in range(0, limit):
            temp = head.next

            head.next = head_r
            head_r = head_r.next
            head = head.next

            if i == limit-1:
                if size%2 == 0:
                    head.next = None
                else:
                    temp.next = None
                    head.next = temp
                break
            else:
                head.next = temp
                head = head.next
        
        



