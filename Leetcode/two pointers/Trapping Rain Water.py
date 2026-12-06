class Solution:
    def trap(self, nums: list[int]) -> int:
        left=[0]*(len(nums))
        right=[0]*(len(nums))
        for i,num in enumerate(nums):
            left[i]=num if i==0 else max(left[i-1],num)
        for i,num in reversed(list(enumerate(nums))):
            right[i]=num if i==len(nums)-1 else max(right[i+1],num)
        count=0
        for i,num in enumerate(nums):
            count+=min(left[i],right[i])-num
        return count