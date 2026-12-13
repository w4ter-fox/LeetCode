class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        len_r, len_c = len(matrix), len(matrix[0])
        top, bottom = 0, len_r - 1
        left, right = 0, len_c - 1
        row = -1

        while top <= bottom:
            mid = (top + bottom) // 2
            if matrix[mid][-1] < target:
                top = mid + 1
            elif matrix[mid][0] > target:
                bottom = mid - 1
            else:
                row = mid
                break
        
        if row == -1:
            return False

        while left <= right:
            mid = (left + right) // 2
            if matrix[row][mid] < target:
                left = mid + 1
            elif matrix[row][mid] > target:
                right = mid - 1
            else:
                return True

        return False