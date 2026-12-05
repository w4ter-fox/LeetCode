class Solution:
    def minMoves(self, nums: list[int]) -> int:
        minval = min(nums)

        return sum(num - minval for num in nums)