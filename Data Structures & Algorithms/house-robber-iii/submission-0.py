# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:

        ans = -float("inf")

        def dfs(node):
            nonlocal ans
            if not node:
                return (0,0)

            l1, l2 = dfs(node.left)
            r1, r2 = dfs(node.right)

            #with node
            with_node = node.val + r2 + l2

            #without node
            without_node = max(l1,l2) + max(r1,r2)

            return (with_node, without_node) 


        ans = max(dfs(root))
        return ans




        