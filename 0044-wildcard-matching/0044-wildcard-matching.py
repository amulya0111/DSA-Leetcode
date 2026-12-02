class Solution(object):
    def isMatch(self, s, p):
        """
        :type s: str
        :type p: str
        :rtype: bool
        """
        n=len(s)
        m=len(p)
        def match(i,j,s,p,dp):
            # if both are exhausted
            if i<0 and j<0:
                return True
            if i<0 and j>=0:
                # if p is left , it has to be all stars 
                for k in range(j+1):
                    if p[k]=="*":
                        continue
                    else:
                        return False
                return True
            # if p is gone , nothing is left to be compared with OG s
            if i>=0 and j<0:
                return False
            if dp[i][j]!=-1:
                return dp[i][j]
            if p[j]=="?" or p[j]==s[i]:
                dp[i][j]= match(i-1,j-1,s,p,dp)
                return dp[i][j]
            if p[j]=="*":
                dp[i][j]= match(i-1,j,s,p,dp) or match(i,j-1,s,p,dp)
                return dp[i][j]
            return False

        dp=[[-1]*m for i in range(n)]
        return match(len(s)-1,len(p)-1,s,p,dp)

        # TABULATE 
        