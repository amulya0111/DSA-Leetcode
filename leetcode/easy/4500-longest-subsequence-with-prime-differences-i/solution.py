# class Solution(object):
#     def longestGoodSubsequence(self, nums):
#         """
#         :type nums: List[int]
#         :rtype: int
#         """
#         n=len(nums)
#         dp=[[-1]*n for i in range(n)]
#         def find(x):
#             if x<2:
#                 return False
#             for j in range(2,int(x**0.5)+1
#                 if x%j==0:
#                     return False
#             return True
#         ans=1
#         for i in range(n):
#             for j in range(i):
#                 if find(i-j):
#                     dp[i]=max(dp[i],dp[j]+1)
#         return ans 
class Solution(object):
    def longestGoodSubsequence(self, nums):
        n=len(nums)
        dp=[1]*n
        def find(x):
            if x<2:                
                return False
            for j in range(2,int(x**0.5)+1):
                if x%j==0:
                    return False
            return True
        ans=1
        for i in range(n):
            for j in range(i):
                if find(i-j):
                    dp[i]=max(dp[i],dp[j]+1)
            ans=max(ans,dp[i])
        return ans