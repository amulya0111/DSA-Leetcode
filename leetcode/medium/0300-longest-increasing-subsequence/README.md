# Longest Increasing Subsequence

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array `nums`, return *the length of the longest  **strictly increasing**   subsequence***.

 

Original
Python
 **Example 1:** 

```
Input: nums = [10,9,2,5,3,7,101,18]
Output: 4
Explanation: The longest increasing subsequence is [2,3,7,101], therefore the length is 4.

```

 **Example 2:** 

```
Input: nums = [0,1,0,3,2,3]
Output: 4

```

 **Example 3:** 

```
Input: nums = [7,7,7,7,7,7,7]
Output: 1

```

 

 **Constraints:** 

- 1 <= nums.length <= 2500
- -104 <= nums[i] <= 104

 

 **Follow up:**  Can you come up with an algorithm that runs in `O(n log(n))` time complexity?

## Solution

**Language:** Python  
**Runtime:** 2325 ms (beats 17.00%)  
**Memory:** 12.6 MB (beats 35.02%)  
**Submitted:** 2026-12-06T17:11:53.359Z  

```py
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
        #     ans=0+longest(ind+1,prev_ind,nums,dp)
        #     if prev_ind==-1 or nums[ind]>nums[prev_ind]:
        #         ans=max(ans,1+longest(ind+1,ind,nums,dp)) #if picking gives greater or not picking 
        #     dp[ind][prev_ind+1]=ans  #as we are using 1 based indexing in dp(coordinate shift, hence the +1)
        #     return ans
        # dp=[[-1]*(len(nums)+1) for i in range(len(nums))]
        # return longest(0,-1,nums,dp)

        # TABULATION
        # n=len(nums)
        # dp=[[0]*(n+1) for i in range(n+1)]
        # ans=0
        # for ind in range(n-1,-1,-1):
        #     for prev_ind in range(ind-1,-2,-1): #ind-1 as we need to dearch prev_ind ones 
        #         ans=0+dp[ind+1][prev_ind+1]
        #         if prev_ind==-1 or nums[ind]>nums[prev_ind]:
        #             ans=max(ans,1+dp[ind+1][ind+1]) #if picking gives greater or not picking 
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

        # # OPTIMIZED
        # ans=[]
        # for i in range(len(nums)):
        #     if not ans or ans[-1]<nums[i]:
        #         ans.append(nums[i])
        #     else:
        #         pos=bisect_left(ans,nums[i])
        #         ans[pos]=nums[i] 
        # return len(ans)


        # try to print
        # as the no. itself can be of at least length 1, initialise dp with 1
        n=len(nums)
        dp=[1]*(n)
        # maxi=1
        for i in range(n):
            for prev in range(i):
                if nums[prev]<nums[i]:
                    dp[i]=max(dp[i],1+dp[prev])
        return max(dp)
```

---

[View on LeetCode](https://leetcode.com/problems/longest-increasing-subsequence/)