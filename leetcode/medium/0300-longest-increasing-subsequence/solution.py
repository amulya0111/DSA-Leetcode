from bisect import bisect_left 
class Solution(object):
    def lengthOfLIS(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        ans=[]
        for i in range(len(nums)):
            if not ans or ans[-1]<nums[i]:
                ans.append(nums[i])
            else:
                pos=bisect_left(ans,nums[i])
                ans[pos]=nums[i] 
        return len(ans)