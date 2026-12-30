# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        if len(lists) == 1:
            return lists[0]
        pivot = len(lists)//2
        s1 = self.mergeKLists(lists[:pivot])
        s2 = self.mergeKLists(lists[pivot:])
        return self.merge(s1, s2)

    
    def merge(self, s1: Optional[ListNode], s2: Optional[ListNode]):
        s3 = node = ListNode(0, None)
        while s1 and s2:
            v1 = s1.val 
            v2 = s2.val
            if v1 <= v2:
                node.next = s1
                s1 = s1.next
            elif v2 < v1:
                node.next = s2
                s2 = s2.next
            node = node.next
        node.next = s1 if s1 else s2
        return s3.next


        