from collections import defaultdict
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        hash=defaultdict(int)
        for i in arr:
            hash[i]+=1
        
        for key,value in hash.items():
            if value==1:
                k-=1
            if k==0:
                return key
        return ""