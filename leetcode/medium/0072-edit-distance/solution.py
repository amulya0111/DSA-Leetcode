class Solution(object):
    def minDistance(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: int
        """
        # # RECURSIVE
        # def find(i,j,word1,word2):
        #     if i==len(word1):
        #         return len(word2)-j
        #     if j==len(word2):
        #         return len(word1)-i
        #     if word1[i]==word2[j]:
        #         return 0+find(i+1,j+1,word1,word2)
        #     insert= find(i,  j+1,word1,word2)
        #     delete= find(i+1,j  ,word1,word2)
        #     replace=find(i+1,j+1,word1,word2)
        #     return 1+ min(insert,delete,replace)
        # return find(0,0,word1,word2)


        # TABULATEE
        n=len(word1)
        m=len(word2)

        dp=[[0]*(m+1) for i in range(n+1)]

        for i in range(n+1):
            dp[i][0]=i

        for j in range(m+1):
            dp[0][j]=j

        for i in range(1,n+1):
            for j in range(1,m+1):
                if word1[i-1]==word2[j-1]:
                    dp[i][j]=dp[i-1][j-1]
                else:
                    dp[i][j]=1+min(
                        dp[i][j-1],
                        dp[i-1][j],
                        dp[i-1][j-1]
                    )

        return dp[n][m]