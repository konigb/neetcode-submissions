# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # walk down the tree on both sides record the parents
        p1 = []
        p2 = []
        items = [p, q]
        for i in range(0,2):
            node = root
            target = items[i]
            while node:
                if i == 0:
                    p1.append(node)
                else:
                    p2.append(node)
                
                if node == target:
                    break
                if target.val < node.val:
                    node = node.left
                else:
                    node = node.right
        # return the last common value
        res = 0
        while res < len(p1) and res < len(p2):
            if p1[res] != p2[res]:
                break
            res += 1
        return p1[res-1]
    
        