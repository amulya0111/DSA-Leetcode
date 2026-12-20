class Solution(object):
    def countGoodArrays(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
    
        if len(nums)==1:
            return nums[0]
        n=len(nums)
        maxi=max(nums)
        dp=[[0]*(maxi+2) for i in range(n)]
        for j in range(1,nums[0]+1):
            dp[0][j]=1
        # using 1 based index
        for i in range(1,n):
            # we gottaa be including num[i] itself too
            for j in range(1,nums[i]+1):
                dp[i][j]=(dp[i-1][j-1]+dp[i-1][j]+dp[i-1][j+1])%(10**9+7)

        return sum(dp[n-1])%(10**9+7)