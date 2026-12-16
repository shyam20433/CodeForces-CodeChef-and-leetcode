class Solution:
    def isSumEqual(self, firstWord: str, secondWord: str, targetWord: str) -> bool:
        sum1=0
        sum2=0
        sum3=0
        for i in firstWord:
            sum1=sum1*10+abs(ord(i)-ord('a'))
        for i in secondWord:
            sum2=sum2*10+abs(ord(i)-ord('a'))
        for i in targetWord:
            sum3=sum3*10+abs(ord(i)-ord('a'))
        return sum1+sum2==sum3