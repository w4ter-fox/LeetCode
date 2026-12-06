# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        nums = []
        curr_num = []

        def dfs(node):
            if not node:
                return 

            curr_num.append(str(node.val))
            
            if not node.left and not node.right:
                nums.append("".join(curr_num))

            else:
                dfs(node.left)
                dfs(node.right)

            curr_num.pop()


        dfs(root)
        return sum(int(x) for x in nums)