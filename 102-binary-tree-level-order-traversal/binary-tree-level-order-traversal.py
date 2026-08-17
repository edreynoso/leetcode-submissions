# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        if not root:
            return []
        
        q = collections.deque()

        q.append(root)

        levels = []

        while q:

            n = len(q)

            level = []

            for i in range(n):

                node = q.popleft()

                if node.left:

                    q.append(node.left)

                if node.right:

                    q.append(node.right)

                level.append(node.val)

            levels.append(level)

        return levels



