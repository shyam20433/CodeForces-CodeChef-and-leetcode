class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        if len(num)==k:
            return "0"
        stack=[]
        for i in num:
            i=int(i)
            while stack and k and stack[-1]>i:
                stack.pop()
                k-=1
            stack.append(i)
        final="".join(str(i) for i in stack).lstrip('0') 
        if k:
            final=final[:-k]
        if final=="":
            return "0"
        return final