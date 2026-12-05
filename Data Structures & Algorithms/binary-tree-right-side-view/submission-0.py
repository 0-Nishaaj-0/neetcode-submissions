# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        que = deque()
        output = []
        def bfs(node):
            if not node:
                return[]
            que.append(node)
            while que:
                rightMost = que[-1]
                output.append(rightMost.val)
                for n in range(len(que)):
                    current = que.popleft()

                    if current.left:
                        que.append(current.left)
                    if current.right:
                        que.append(current.right)
            #here 
            return output
        return bfs(root)

