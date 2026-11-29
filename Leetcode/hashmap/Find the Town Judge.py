class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        trust_others=Counter([a for a,b in trust])
        trust_by=Counter([b for a,b in trust])

        for i in range(1,n+1):
            if trust_others[i]==0 and trust_by[i]==n-1:
                return i
        return -1