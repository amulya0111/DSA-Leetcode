class Solution(object):
    def largestDivisibleSubset(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        nums.sort()
        dp=[-1]*len(nums)
        def findsubset(ind,path,nums,largest,dp):
            if ind==len(nums):
                return path[:] 
            if len(path)!=0 and nums[ind]%path[-1]!=0:
                return findsubset(ind+1,path,nums,largest,dp)
            path.append(nums[ind])
            if len(largest)<len(path):
                largest=path[:]
            
            if dp[ind]!=-1:
                return dp[ind]
            pick=findsubset(ind+1,path,nums,largest,dp)
            path.pop()
            notpick=findsubset(ind+1,path,nums,largest,dp)
            dp[ind]=pick if len(pick)>len(notpick) else notpick
            return dp[ind]
        return findsubset(0,[],nums,[],dp)

