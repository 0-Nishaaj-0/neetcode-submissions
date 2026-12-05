# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        que = deque()
        level = 0
        que.append(root)

        if not root:
            return 0
        while que:
            level+=1
            print(level)
            for n in range(len(que)):
                node = que.popleft()

                if node.left:
                    que.append(node.left)
                if node.right:
                    que.append(node.right)
                
                #at this point new level nodes have been added
        return level

