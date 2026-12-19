from bisect import bisect_left 
class Solution(object):
    def lengthOfLIS(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # #   MEMOIZATION
        # # coordinate shift 
        # def longest(ind,prev_ind,nums,dp):
        #     if ind==len(nums):
        #         return 0
        #     if dp[ind][prev_ind+1]!=-1:
        #         return dp[ind][prev_ind+1]
        #     ans=0+longest(ind+1,prev_ind,nums,dp) #notpick
        #     if prev_ind==-1 or nums[ind]>nums[prev_ind]: #pick only if empty or valid
        #         ans=max(ans,1+longest(ind+1,ind,nums,dp)) #if picking gives greater or not picking 
        #     dp[ind][prev_ind+1]=ans  #as we are using 1 based indexing in dp(coordinate shift, hence the +1)
        #     return ans
        # dp=[[-1]*(len(nums)+1) for i in range(len(nums))]
        # return longest(0,-1,nums,dp)

        # # TABULATION
        # n=len(nums)
        # dp=[[0]*(n+1) for i in range(n+1)]
        # ans=0
        # for ind in range(n-1,-1,-1):
        #     for prev_ind in range(ind-1,-2,-1): #ind-1 as we need to dearch prev_ind ones 
        #         ans=0+dp[ind+1][prev_ind+1]
        #         if prev_ind==-1 or nums[ind]>nums[prev_ind]:
        #             ans=max(ans,1+dp[ind+1][prev_ind+1]) #if picking gives greater or not picking 
        #         dp[ind][prev_ind+1]=ans  #as we are using 1 based indexing in dp(coordinate shift, hence the +1)
        # return dp[0][0]

        # # SINGLE-ARRAY
        # n=len(nums)
        # dp=prev=[0]*(n+1)
        # ans=0
        # for ind in range(n-1,-1,-1):
        #     for prev_ind in range(ind-1,-2,-1): #ind-1 as we need to dearch prev_ind ones 
        #         ans=0+prev[prev_ind+1]
        #         if prev_ind==-1 or nums[ind]>nums[prev_ind]:
        #             ans=max(ans,1+prev[ind+1]) #if picking gives greater or not picking 
        #         dp[prev_ind+1]=ans  #as we are using 1 based indexing in dp(coordinate shift, hence the +1)
        #     prev=dp[:]
        # return prev[0]

    #     # OPTIMIZED
    #     ans=[]
    #     for i in range(len(nums)):
    #         if not ans or ans[-1]<nums[i]:
    #             ans.append(nums[i])
    #         else:
    #             pos=bisect_left(ans,nums[i])
    #             ans[pos]=nums[i] 
    #     return len(ans)


    #     # optimized simple version
    #     # as the no. itself can be of at least length 1, initialise dp with 1
        n=len(nums)
        dp=[1]*(n)
        # maxi=1
        for i in range(n):
            for prev in range(i):
                if nums[prev]<nums[i]:
                    dp[i]=max(dp[i],1+dp[prev])
        return max(dp)
    #     # @@@@@@@@  IN CODECHEF WE WILL INCLUDE EQUAL NUMBERS IN LIS BUT NOT IN LEETCODE
    #     # HENCE < IN LEETCODE, AND <= IN CODECHEF @@@@@@@@@
    # #     # now to print the lis 
    # #     # we will use backtrack
    # #     n=len(nums)
    # #     dp=[1]*(n)
    # #     hsh=[0]*n
    # #     last_i=0
    # #     maxi=1
    # #     for i in range(n):
    # #         hsh[i]=i
    # #         for prev in range(i):
    # #             if nums[prev]<nums[i] and 1+dp[prev]> dp[i]:
    # #                 dp[i]=max(dp[i],1+dp[prev])
    # #                 hsh[i]=prev
    # #             # nothing speacial , we just want the longest's prev value , instead of putting two conditions we used this way 
    # #         if dp[i]>maxi:
    # #             maxi=dp[i]
    # #             last_i=i
    # #     ans=[]
    # #     while hsh[last_i]!=last_i:
    # #         ans.append(nums[last_i])
    # #         last_i=hsh[last_i]

    # #     ans.append(nums[last_i])

    # #     ans.reverse()
    # #     print(ans)
    # #     # return max(dp)
    # # find([5,4,22,10,16,2,0,18],8)