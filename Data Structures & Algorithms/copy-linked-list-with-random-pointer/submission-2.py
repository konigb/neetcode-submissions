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
            if hashmap.get(curr, None) == None:
                deep_cpy = Node(curr.val, None)
                hashmap[curr] = deep_cpy

            if curr.next != None and hashmap.get(curr.next, None) == None:
                deep_cpy = Node(curr.next.val, None)
                tmp = hashmap[curr]
                tmp.next = deep_cpy
                hashmap[curr] = tmp
                hashmap[curr.next] = deep_cpy
            else:
                hashmap[curr].next = hashmap[curr.next] if curr.next else None

            if curr.random != None and hashmap.get(curr.random, None) == None:
                deep_cpy = Node(curr.random.val, None)
                tmp = hashmap[curr]
                tmp.random = deep_cpy
                hashmap[curr] = tmp
                hashmap[curr.random] = deep_cpy
            else:
                hashmap[curr].random = hashmap[curr.random] if curr.random else None

            curr = curr.next
        # node = head
        # while node:
        #     new = hashmap[node]
        #     if node.next:
        #         new.next = hashmap[node.next]
        #     if node.random:
        #         new.random = hashmap[node.random]
        #     hashmap[node] = new

        #     node = node.next
        
        return hashmap[head] if head else None
