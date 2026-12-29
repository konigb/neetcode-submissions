# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # while list1 and list2 are not empty walk down them
        # compare each node and take the larger and move it forward
        # add the rest of what is left
        list3 = ListNode(0, None)
        head = list3
        while list1 and list2:
            if list1.val < list2.val:
                head.next = ListNode(list1.val, None)
                list1 = list1.next
            else:
                head.next = ListNode(list2.val, None)
                list2 = list2.next
            head = head.next
        
        while list1:
            head.next = ListNode(list1.val, None)
            head = head.next
            list1 = list1.next
        while list2:
            head.next = ListNode(list2.val, None)
            head = head.next
            list2 = list2.next
        
        return list3.next