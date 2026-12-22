import heapq
from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count=Counter(s)
        mini=list(count.values())
        heapq.heapify(mini)
        ans=0
        while len(mini)>k:
            ans+=heapq.heappop(mini)
        return ans