class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n=len(nums)
        P=[0]*(n+1)
        C=[0]*(n+1)
        for i in range(n):
            P[i+1]=P[i]+nums[i]
            C[i+1]=C[i]+cost[i]
        dp=[0]+[float('inf')]*n
        for j in range(1,n+1):
            dp[j]=min(dp[i]+P[j]*(C[j]-C[i])+k *(C[n]-C[i]) for i in range(j))
        return dp[n]                        
