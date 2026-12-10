class Solution(object):
    def profitableSchemes(self, n, minProfit, group, profit):
        '''
        technically it is a 0/1 knapsack
        AS one member only participates in one crime at a time
        for profit[i] requires group[i] members 
        we find a subset of crimes where profitofsubset>=minprofit 
        return no. of ways 
        treat n like target,reduce it at every pick/notpick as per required group
        count the subset only if profit is valid  
        '''   
        m=len(group)     
        # dp=[[[-1]*(minProfit+1) for j in range(n+1)] for i in range(m+1)]
        # def count(i,currprofit,n,group,profit,minProft,dp):
        #     # base
        #     if i<0:                 
        #         return 0
        #     # not pick case
        #     if n<group[i]:             
        #         return count(i-1,currprofit,n,group,profit,minProfit,dp)
        #     newprofit=min(currprofit,minProfit,dp)
        #     if dp[i][n][newprofit]!=-1:
        #         return dp[i][n][newprofit]
        #     # count case
        #     if currprofit+profit[i]>=minProfit:
        #         pick=1+count(i-1,currprofit+profit[i],n-group[i],group,profit,minProfit,dp)
        #     else:
        #         pick=count(i-1,currprofit+profit[i],n-group[i],group,profit,minProfit,dp)
        #     notpick=count(i-1,currprofit,n,group,profit,minProfit,dp)
        #     dp[i][n][newprofit]=pick+notpick
        #     return pick+notpick
        # ans= count(m-1,0,n,group,profit,minProfit,dp)%(10**9+7)
        # return ans if minProfit!=0 else  ans+1
    
        # TABULIZE
        dp=[[[0]*(minProfit+1) for j in range(n+1)] for i in range(m+1)]
        # 1 based indexing 
        for members in range(n+1):
            dp[0][members][0]=1
        for i in range(1,m+1):
            for members in range(n+1):
                for currprofit in range(minProfit+1):
                    # count case
                    pick=0

                    if members>=group[i-1]:
                        newprofit=max(currprofit-profit[i-1],0)
                        pick=dp[i-1][members-group[i-1]][newprofit]


                    notpick=dp[i-1][members][currprofit]
                    
                    dp[i][members][currprofit]=(pick+notpick)%(10**9+7)
        return dp[m][n][minProfit]
                    