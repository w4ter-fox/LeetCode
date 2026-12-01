class Solution:
    def maxDepthAfterSplit(self, seq: str) -> list[int]:
        ans = []
        stack = []

        for ch in seq:
            if ch == "(":
                group = len(stack) % 2
                stack.append(group)
                ans.append(group)
            else:
                group = stack.pop()
                ans.append(group)

        return ans