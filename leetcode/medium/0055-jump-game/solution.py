class Solution(object):
    def canJump(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        toreach=len(nums)-1
        reachabletill=0
        for i in range(len(nums)):
            if reachabletill==toreach:
                return True
            if i>reachabletill:
                return False
            reachabletill=max(reachabletill,i+nums[i])
        return True