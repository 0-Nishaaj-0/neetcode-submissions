# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        #current path can be seen set
        #each node add current node to seen 
        #if node.val > max currentPath count+=1
        currentPathMax = root.val
        count = 0
        def dfs(node, currentPathMax):
            nonlocal count
            
            currentPathMax = max(currentPathMax, node.val)
            if node.val>=currentPathMax:
                count+= 1
            if node.left:
                left = dfs(node.left, currentPathMax) 
            if node.right:
                right = dfs(node.right, currentPathMax)


        dfs(root, currentPathMax)
        return count
            