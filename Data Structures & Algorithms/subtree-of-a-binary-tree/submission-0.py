# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        #keep recursing until node found 
        #when node found call same tree in it

        def sameTree(p,q):

            current = False

            if not p and not q:
                return True
            if not p and q:
                return False
            if p and not q:
                return False
            if p and q and p.val != q.val:
                return False
            
            #otherwise nodes are equal check sub trees
            current = True
            left = sameTree(p.left, q.left) # left sub tree
            right = sameTree(p.right, q.right) #right subtree
            
            return current and left and right
        
            #keep recursing until node found 
            #when node found call same tree on it

        def dfs(node, subRoot):
                
            if not node:
                return False
                
            if node.val == subRoot.val:
                if sameTree(node,subRoot):
                    return True 
                
                #otherwise check other nodes
                
                
            left = dfs(node.left,subRoot) #T or F whether tree found in left subtree
            right = dfs(node.right,subRoot) #T or F whether tree found in right subtree
                #if either of the trees have subroot retru
            return left or right
            
        if dfs(root, subRoot):
            return True
        return False
        
        