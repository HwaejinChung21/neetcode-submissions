# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        res = []
        q = deque()
        q.append(root)

        while q:
            for _ in range(len(q)):
                popped = q.popleft()

                if popped.left:
                    q.append(popped.left)

                if popped.right:
                    q.append(popped.right)
            
            res.append(popped.val)
        
        return res

            
