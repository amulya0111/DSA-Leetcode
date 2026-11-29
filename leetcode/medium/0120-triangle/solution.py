class Solution(object):
    def minimumTotal(self, triangle):
        """
        :type triangle: List[List[int]]
        :rtype: int
        """
        n=len(triangle)
        prev=[0]*(n+1)
        dp=[0]*(n+1)
        for i in range(n-1,-1,-1):
            for j in range(i,-1,-1):
                down=triangle[i][j]+dp[j]
                right=triangle[i][j]+prev[j+1]
                dp[j]=min(right,down)
            prev=dp[:]
        return prev[0]