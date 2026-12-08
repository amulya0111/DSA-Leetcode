# Largest Divisible Subset

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a set of  **distinct**  positive integers `nums`, return the largest subset `answer` such that every pair `(answer[i], answer[j])` of elements in this subset satisfies:

- answer[i] % answer[j] == 0, or
- answer[j] % answer[i] == 0

If there are multiple solutions, return any of them.

 

Original
Python
 **Example 1:** 

```
Input: nums = [1,2,3]
Output: [1,2]
Explanation: [1,3] is also accepted.

```

 **Example 2:** 

```
Input: nums = [1,2,4,8]
Output: [1,2,4,8]

```

 

 **Constraints:** 

- 1 <= nums.length <= 1000
- 1 <= nums[i] <= 2 * 109
- All the integers in nums are unique.

## Solution

**Language:** Python  
**Runtime:** 0 ms  
**Memory:** 13 MB  
**Submitted:** 2026-12-08T17:33:47.212Z  

```py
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


```

---

[View on LeetCode](https://leetcode.com/problems/largest-divisible-subset/)