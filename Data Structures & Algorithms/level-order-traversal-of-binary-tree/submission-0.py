# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        output = []
        level = [] #each level i want this array to contain its levels elements
        que = deque()

        if not root:
            return []
        
        que.append(root)

        while que:
            level = []
            for n in range(len(que)):
                node = que.popleft()
                if node.left:
                    que.append(node.left)
                if node.right:
                    que.append(node.right)
                level.append(node.val)
            
            output.append(level)
        return output

