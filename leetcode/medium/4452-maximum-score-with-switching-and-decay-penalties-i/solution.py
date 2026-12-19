class Solution(object):
    def maxScore(self, events, transitionCost, decay):
        """
        :type events: List[List[int]]
        :type transitionCost: List[List[int]]
        :type decay: List[int]
        :rtype: int
        """
        n=len(events)
        dp=[[-10**30]*3 for i in range(n)]
        prefix=[[0]*(n+1) for i in range(3)]
        for s in range(3):
            for i in range(n):
                prefix[s][i+1]=prefix[s][i]+events[i][s]
        for i in range(n):
            for s in range(3):
                for j in range(i+1):
                    length=i-j+1
                    pts=prefix[s][i+1]-prefix[s][j]
                    penalty=decay[s]*length*(length-1)//2
                    if j==0:
                        dp[i][s]=max(dp[i][s],pts-penalty)
                    else:
                        for p in range(3):
                            if p!=s:
                                score=dp[j-1][p]-transitionCost[p][s]
                                score+=pts-penalty
                                dp[i][s]=max(dp[i][s],score)
        return max(dp[n-1])