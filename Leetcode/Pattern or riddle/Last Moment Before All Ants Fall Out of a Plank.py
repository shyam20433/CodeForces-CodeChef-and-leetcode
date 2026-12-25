class Solution:
    def getLastMoment(self, n: int, left: list[int], right: list[int]) -> int:
        maxi=0
        for i in range(len(right)):
            maxi=max(maxi,n-right[i])
        
        for i in range(len(left)):
            maxi=max(maxi,left[i])
        return maxi