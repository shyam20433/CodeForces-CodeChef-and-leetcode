class Solution:
    def mincostTickets(self, days: list[int], costs: list[int]) -> int:
        dp=[0]*366
        for i in range(1,366):
            if i not in set(days):
                dp[i]=dp[i-1]
            else:
                dp[i]=min(dp[i-1]+costs[0],
                dp[max(0,i-7)]+costs[1],
                dp[max(0,i-30)]+costs[2])
            
        return dp[days[-1]]