class Solution(object):
    def extremumRatioSum(self, nums):
        """
        :type nums: List[int]
        :rtype: float
        """
        n=len(nums)
        def find(i,j,mx,mn):
            if j==n:
                return 0.0
            mx=max(mx,nums[j])
            mn=min(mn,nums[j])
            ans=float(mx)/mn
            return ans +find(i,j+1,mx,mn)
        ans=0.0
        for i in range(n):
            ans+=find(i,i,nums[i],nums[i])
        return ans