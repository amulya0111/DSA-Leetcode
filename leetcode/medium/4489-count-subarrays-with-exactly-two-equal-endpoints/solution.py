class Solution(object):
    def countSubarrays(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        prev={}
        resu=0
        for i in range(len(nums)):
            if nums[i] in prev:
                resu+=1
            prev[nums[i]]=i
        return resu