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
**Runtime:** 5 ms (beats 94.68%)  
**Memory:** 12.3 MB (beats 79.69%)  
**Submitted:** 2026-12-03T04:02:35.236Z  

```py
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
```

---

[View on LeetCode](https://leetcode.com/problems/longest-increasing-subsequence/)