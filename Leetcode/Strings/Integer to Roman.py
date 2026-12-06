class Solution:
    def intToRoman(self, num: int) -> str:
        dictionary={
            "M":1000,"CM":900,"D":500,"CD":400,"C":100,"XC":90,
            "L":50,"XL":40,"X":10,"IX":9,    "V":5,"IV":4,"I":1}
        res=[]
        for symbol,value in dictionary.items():
            count,num=divmod(num,value)
            res.append(symbol*count)
        return "".join(res)

