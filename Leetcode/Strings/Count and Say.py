class Solution:
    def countAndSay(self, n: int) -> str:
        res=[]
        for i in range(n):
            if not res:
                res.append("1")
            else:
                ans=""
                count=1
                for i in range(len(res[-1])-1):
                    if res[-1][i]==res[-1][i+1]:
                        count+=1
                    else:
                        ans+=str(count)+str(res[-1][i])
                        count=1
                ans+=str(count)+str(res[-1][-1])
                res.append(ans)
        return res[-1]