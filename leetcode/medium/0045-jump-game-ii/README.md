# Jump Game II

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given a  **0-indexed**  array of integers `nums` of length `n`. You are initially positioned at index 0.

Each element `nums[i]` represents the maximum length of a forward jump from index `i`. In other words, if you are at index `i`, you can jump to any index `(i + j)` where:

- 0 <= j <= nums[i] and
- i + j < n

Return  *the minimum number of jumps to reach index* `n - 1`. The test cases are generated such that you can reach index `n - 1`.

 

Original
Python
 **Example 1:** 

```
Input: nums = [2,3,1,1,4]
Output: 2
Explanation: The minimum number of jumps to reach the last index is 2. Jump 1 step from index 0 to 1, then 3 steps to the last index.

```

 **Example 2:** 

```
Input: nums = [2,3,0,1,4]
Output: 2

```

 

 **Constraints:** 

- 1 <= nums.length <= 104
- 0 <= nums[i] <= 1000
- It's guaranteed that you can reach nums[n - 1].

## Solution

**Language:** Python  
**Runtime:** 11 ms (beats 25.65%)  
**Memory:** 13 MB (beats 42.68%)  
**Submitted:** 2026-12-12T06:11:59.177Z  

```py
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
        
```

---

[View on LeetCode](https://leetcode.com/problems/jump-game-ii/)