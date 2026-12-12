class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first=0
        second=0
        for num in nums:
            num=abs(num)
            if num>first:
                second=first
                first=num
            elif num>second:
                second=num
        return first*second*10**5
        