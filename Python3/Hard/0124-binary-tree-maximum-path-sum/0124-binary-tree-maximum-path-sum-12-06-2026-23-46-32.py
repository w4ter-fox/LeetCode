# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        max_sum = float("-inf")
        def dfs(node):
            nonlocal max_sum

            if not node:
                return 0

            from_left = max(0, dfs(node.left))
            from_right = max(0, dfs(node.right))

            max_sum = max(max_sum, node.val + from_left + from_right)

            return node.val + max(from_left, from_right)

        dfs(root)
        return max_sum