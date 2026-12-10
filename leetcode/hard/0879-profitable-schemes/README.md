# Profitable Schemes

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

There is a group of `n` members, and a list of various crimes they could commit. The `ith` crime generates a `profit[i]` and requires `group[i]` members to participate in it. If a member participates in one crime, that member can't participate in another crime.

Let's call a  **profitable scheme**  any subset of these crimes that generates at least `minProfit` profit, and the total number of members participating in that subset of crimes is at most `n`.

Return the number of schemes that can be chosen. Since the answer may be very large,  **return it modulo**  `109 + 7`.

 

Original
Python
 **Example 1:** 

```
Input: n = 5, minProfit = 3, group = [2,2], profit = [2,3]
Output: 2
Explanation: To make a profit of at least 3, the group could either commit crimes 0 and 1, or just crime 1.
In total, there are 2 schemes.
```

 **Example 2:** 

```
Input: n = 10, minProfit = 5, group = [2,3,5], profit = [6,7,8]
Output: 7
Explanation: To make a profit of at least 5, the group could commit any crimes, as long as they commit one.
There are 7 possible schemes: (0), (1), (2), (0,1), (0,2), (1,2), and (0,1,2).
```

 

 **Constraints:** 

- 1 <= n <= 100
- 0 <= minProfit <= 100
- 1 <= group.length <= 100
- 1 <= group[i] <= 100
- profit.length == group.length
- 0 <= profit[i] <= 100

## Solution

**Language:** Python  
**Runtime:** 1812 ms (beats 10.00%)  
**Memory:** 41.4 MB (beats 5.00%)  
**Submitted:** 2026-12-10T21:23:06.160Z  

```py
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
                    
```

---

[View on LeetCode](https://leetcode.com/problems/profitable-schemes/)