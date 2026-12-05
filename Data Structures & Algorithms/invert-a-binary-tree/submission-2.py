# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        #do bfs level order traversal
        #current node will add 

        que = deque()
        que.append(root)

        if not root:
            return root
        while que:

            for n in range(len(que)):
                node = que.popleft()

                #if node.left and node.right: #even if a tree has a branch with none and other child is a node. still swap
                  #  node.left, node.right = node.right, node.left
                   # que.append(node.left)
                   # que.append(node.right)
                node.left, node.right = node.right, node.left
                if node.left:
                    que.append(node.left)
                if node.right:
                    que.append(node.right)
        return root
                

        