# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter = 0 #at each node we need to calculate diamter
        
        def dfs(node):
            
            nonlocal diameter

            if not node:
                return 0
            
            left = dfs(node.left)
            right = dfs(node.right)
            
            diameter = max(diameter, left + right) #add left edges and right edges
            return 1 + max(left, right) #tell parent it needs 1 edge to reach me
        
        dfs(root)
        return diameter