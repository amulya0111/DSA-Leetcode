from bisect import bisect_left 
class Solution(object):
    def lengthOfLIS(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # #   MEMOIZATION
        # # coordinate shift 
        # def longest(ind,prev,nums,dp):
        #     if ind==len(nums):
        #         return 0
        #     if dp[ind][prev+1]!=-1:
        #         return dp[ind][prev+1]
        #     ans=0+longest(ind+1,prev,nums,dp)
        #     if prev==-1 or nums[ind]>nums[prev]:
        #         ans=max(ans,1+longest(ind+1,ind,nums,dp)) #if picking gives greater or not picking 
        #     dp[ind][prev+1]=ans  #as we are using 1 based indexing in dp(coordinate shift, hence the +1)
        #     return ans
        # dp=[[-1]*(len(nums)+1) for i in range(len(nums))]
        # return longest(0,-1,nums,dp)

        # TABULATION
        n=len(nums)
        dp=[[0]*(n+1) for i in range(n+1)]
        ans=0
        for ind in range(n-1,-1,-1):
            for prev in range(ind-1,-2,-1): #ind-1 as we need to dearch prev ones 
                ans=0+dp[ind+1][prev+1]
                if prev==-1 or nums[ind]>nums[prev]:
                    ans=max(ans,1+dp[ind+1][ind+1]) #if picking gives greater or not picking 
                dp[ind][prev+1]=ans  #as we are using 1 based indexing in dp(coordinate shift, hence the +1)
        return dp[0][0]
        # # OPTIMIZED
        # ans=[]
        # for i in range(len(nums)):
        #     if not ans or ans[-1]<nums[i]:
        #         ans.append(nums[i])
        #     else:
        #         pos=bisect_left(ans,nums[i])
        #         ans[pos]=nums[i] 
        # return len(ans)