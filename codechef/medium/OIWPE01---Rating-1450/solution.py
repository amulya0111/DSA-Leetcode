def findLongestCommonSubsequence(firstText: str, secondText: str) -> int:
    n=len(firstText)
    m=len(secondText)
    prev=[0]*(m+1)
    dp=[0]*(m+1)
    for i in range(n-1,-1,-1):
        for j in range(m-1,-1,-1):
            if firstText[i]==secondText[j]:
                dp[j]= 1+prev[j+1]
            else:
                dp[j]= max(prev[j],dp[j+1])
        prev=dp[:]
    return prev[0]


