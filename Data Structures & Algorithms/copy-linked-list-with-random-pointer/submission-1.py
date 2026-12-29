"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # use a hashmap
        hashmap = {}
        curr = head
        while curr:
            deep_curr = Node(curr.val, None)
            hashmap[curr] = deep_curr

            curr = curr.next
        node = head
        while node:
            new = hashmap[node]
            if node.next:
                new.next = hashmap[node.next]
            if node.random:
                new.random = hashmap[node.random]
            hashmap[node] = new

            node = node.next
        
        return hashmap[head] if head else None
