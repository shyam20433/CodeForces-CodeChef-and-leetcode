class Solution:
    def asteroidCollision(self, nums: list[int]) -> list[int]:
        res=[]
        for i in nums:
            if i>0:
                res.append(i)
            else:
                while res and res[-1]>0 and abs(res[-1])<abs(i):
                    res.pop()
                if not res:
                    res.append(i)
                elif res[-1]<0:
                    res.append(i)
                
                elif abs(i)==abs(res[-1]):
                    res.pop()
        return res
        