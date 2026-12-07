# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        rightp = root
        leftp = root
        levels = 0

        while rightp:
            leftp = leftp.left
            rightp = rightp.right
            levels += 1

        if not leftp:
            return 2 ** levels - 1

        return 1 + self.countNodes(root.left) + self.countNodes(root.right)