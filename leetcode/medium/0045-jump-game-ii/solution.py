class Solution(object):
    def jump(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        maxreach=0
        n=len(nums)

        # we can call the range as one jump 
        # eg. as soon as i will reach the nums[i] we will count it as one jump, like nums[i]=2 will make 0-2 indexes equal to 1 jump as we can go anywhere between 0-i from 0 where nums[0]=i
        # lets make a var to check
        currmaxjump=nums[0]
        jumps=1
        if len(nums)==1:
            return 0
        for i in range(n-1):
            # if i>maxreach:
            #     return 
            # no need as its guaranteed
            maxreach=max(maxreach,i+nums[i])
            # if maxreach>=n-1:
            #         return jumps
            if i==currmaxjump:
                jumps+=1                
                currmaxjump=maxreach
            

        return jumps
        