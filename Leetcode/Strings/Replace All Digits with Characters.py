class Solution:
    def replaceDigits(self, s: str) -> str:
        s=[i for i in s]
        i=1
        while i<len(s):
            s[i]=chr(ord(s[i-1])+int(s[i]))
            i+=2
        return "".join(s)
        