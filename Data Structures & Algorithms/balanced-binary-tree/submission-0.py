# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        #calculate the height of left and right 
        difference = 0
        def dfs(node):
            nonlocal difference
            if not node:
                return 0
            
            left = dfs(node.left)
            right = dfs(node.right)

            difference = max(difference, abs(left - right))


            return 1 + max(left, right)

        dfs(root)
        if difference > 1:
            return False
        return True
    

