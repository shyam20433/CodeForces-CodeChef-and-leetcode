class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        maxi=float('-inf')
        summ=0
        for i in nums:
            summ+=i
            maxi=max(maxi,summ)
            if summ<0:
                summ=0
        return maxi