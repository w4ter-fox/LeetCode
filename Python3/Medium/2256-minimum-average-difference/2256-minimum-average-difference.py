class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)  
        left_sum = 0         
        diff = []

        for i in range(n):
            left_sum += nums[i]             
            left_avg = left_sum // (i + 1)   

            if i == n - 1:
                right_avg = 0
            else:
                right_sum = total_sum - left_sum       
                right_avg = right_sum // (n - i - 1)  

            avg_diff = abs(left_avg - right_avg)
            diff.append(avg_diff)

        return diff.index(min(diff))
