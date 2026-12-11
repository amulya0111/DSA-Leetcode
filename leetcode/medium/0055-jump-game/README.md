# Jump Game

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given an integer array `nums`. You are initially positioned at the array's  **first index**, and each element in the array represents your maximum jump length at that position.

Return `true` *if you can reach the last index, or* `false` *otherwise*.

 

Original
Python
 **Example 1:** 

```
Input: nums = [2,3,1,1,4]
Output: true
Explanation: Jump 1 step from index 0 to 1, then 3 steps to the last index.

```

 **Example 2:** 

```
Input: nums = [3,2,1,0,4]
Output: false
Explanation: You will always arrive at index 3 no matter what. Its maximum jump length is 0, which makes it impossible to reach the last index.

```

 

 **Constraints:** 

- 1 <= nums.length <= 104
- 0 <= nums[i] <= 105

## Solution

**Language:** Python  
**Runtime:** 49 ms (beats 10.54%)  
**Memory:** 12.9 MB (beats 74.08%)  
**Submitted:** 2026-12-11T18:28:37.550Z  

```py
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
```

---

[View on LeetCode](https://leetcode.com/problems/jump-game/)