class Solution:
    def canSeePersonsCount(self, nums: list[int]) -> list[int]:
        res=[0]*(len(nums))
        stack=[]
        for i in range(len(nums)-1,-1,-1):
            count=0
            while stack and stack[-1]<nums[i]:
                count+=1
                stack.pop()
            if stack:
                count+=1
            stack.append(nums[i])
            res[i]=count
        return res