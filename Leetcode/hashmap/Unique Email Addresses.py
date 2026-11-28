class Solution:
    def numUniqueEmails(self, emails: list[str]) -> int:
        hash={}
        for email in emails:
            local,domain=email.split("@")
            local=local.split("+")[0]
            local=local.replace(".","")
            hash[local+"@"+domain]=1
        return len(hash)
        # for email in emails:
        #     mail=""
        #     j=0
        #     while j<len(email):
        #         if email[j]=="@":
        #             while j<len(email):
        #                 mail+=email[j]
        #                 j+=1
        #         elif email[j]=="+":
        #             while email[j]!="@":
        #                 j+=1
        #             j-=1
        #         elif email[j]==".":
        #             pass
        #         else:
        #             mail+=email[j]
        #         j+=1
        #     hash[mail]=1
        # return len(hash)