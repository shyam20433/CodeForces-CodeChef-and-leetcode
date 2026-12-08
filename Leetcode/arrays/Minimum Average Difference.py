class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        left = 0
        right = sum(nums)
        mini = float("inf")
        index = 0
        n = len(nums)
        for i in range(n):
            left += nums[i]
            right -= nums[i]
            right_avg = 0 if i == n - 1 else right // (n - i - 1)
            left_avg = left // (i + 1)
            diff = abs(left_avg - right_avg)
            # print(diff,i)
            if diff < mini:
                mini = diff
                index = i
        return index