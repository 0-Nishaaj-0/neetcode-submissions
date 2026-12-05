# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

        def dfs(p, q):

            if (p == None and q ==None):
                return True
            if (p==None and q):
                return False
            if (p and q == None):
                return False
            if(p.val != q.val):
                return False
            #if(p and q and p.val == q.val):
             #   return True #this would not check sub trees

            left = dfs(p.left,q.left) #left subtree is all equal
            right = dfs(p.right,q.right) #right sub tree is all equal
            return left and right #this node is equal but return whter its subtrees are equal
        return dfs(p,q)
            
        
        