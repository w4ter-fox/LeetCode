# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        count = 0
        ans = 0
        def dfs(root: TreeNode | None):
            nonlocal count, ans

            if not root:
                return None

            dfs(root.left)
            count += 1
            if count == k:
                ans = root.val
                return 
                

            dfs(root.right)


        dfs(root)
        return ans
