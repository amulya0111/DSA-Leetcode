class Solution(object):
    def isMatch(self, s, p):
        """
        :type s: str
        :type p: str
        :rtype: bool
        """
        n=len(s)
        m=len(p)
        # def match(i,j,s,p,dp):
        #     # if both are exhausted
        #     if i<0 and j<0:
        #         return True
        #     if i<0 and j>=0:
        #         # if p is left , it has to be all stars 
        #         for k in range(j+1):
        #             if p[k]=="*":
        #                 continue
        #             else:
        #                 return False
        #         return True
        #     # if p is gone , nothing is left to be compared with OG s
        #     if i>=0 and j<0:
        #         return False
        #     if dp[i][j]!=-1:
        #         return dp[i][j]
        #     if p[j]=="?" or p[j]==s[i]:
        #         dp[i][j]= match(i-1,j-1,s,p,dp)
        #         return dp[i][j]
        #     if p[j]=="*":
        #         dp[i][j]= match(i-1,j,s,p,dp) or match(i,j-1,s,p,dp)
        #         return dp[i][j]
        #     return False

        # dp=[[-1]*m for i in range(n)]
        # return match(len(s)-1,len(p)-1,s,p,dp)

        # # TABULATE 
        # dp=[[-1]*(m+1) for i in range(n+1)]
        # for i in range(n+1):
        #     for j in range(m+1):
        #         # as it is a 1 based indexing , the <0 ==0 base cases will increment 
        #         # if both are exhausted
        #         if i==0 and j==0:
        #             dp[i][j]= True
        #             continue
        #         if i==0 and j>0:
        #             # if p is left , it has to be all stars                                               
        #             dp[i][j]= True
        #             for k in range(1,j+1):
        #                 if p[k-1]=="*":
        #                     continue
        #                 else:
        #                     dp[i][j]= False
        #                     break
                    
        #             continue
        #         # if p is gone , nothing is left to be compared with OG s
        #         if i>0 and j==0:
        #             dp[i][j]= False
        #             continue
        #         if p[j-1]=="?" or p[j-1]==s[i-1]:
        #             dp[i][j]= dp[i-1][j-1]
        #             continue
        #         if p[j-1]=="*":
        #             dp[i][j]= dp[i-1][j] or dp[i][j-1]
        #             continue                  
        #         else :
        #             dp[i][j]=False
        #             continue
        # return dp[n][m] 

        # SINGLE-ARRAY OPTIMIZATION
        prev=[-1]*(m+1)
        dp=[-1]*(m+1)
        for i in range(n+1):
            for j in range(m+1):
                # as it is a 1 based indexing , the <0 ==0 base cases will increment 
                # if both are exhausted
                if i==0 and j==0:
                    dp[j]= True
                    continue
                if i==0 and j>0:
                    # if p is left , it has to be all stars                                               
                    dp[j]= True
                    for k in range(1,j+1):
                        if p[k-1]=="*":
                            continue
                        else:
                            dp[j]= False
                            break
                    
                    continue
                # if p is gone , nothing is left to be compared with OG s
                if i>0 and j==0:
                    dp[j]= False
                    continue
                if p[j-1]=="?" or p[j-1]==s[i-1]:
                    dp[j]= prev[j-1]
                    continue
                if p[j-1]=="*":
                    dp[j]= prev[j] or dp[j-1]
                    continue                  
                else :
                    dp[j]=False
                    continue
            prev=dp[:]
        return prev[m]