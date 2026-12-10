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
**Runtime:** 238 ms (beats 63.53%)  
**Memory:** 12.5 MB (beats 15.41%)  
**Submitted:** 2026-12-10T18:29:05.255Z  

```py
class Solution(object):
    def largestDivisibleSubset(self, nums):
        nums.sort()
        n=len(nums)

        dp=[1]*n
        hsh=[i for i in range(n)]

        maxi=1
        last_i=0

        for i in range(n):
            for prev in range(i):
                if nums[i]%nums[prev]==0 and 1+dp[prev]>dp[i]:
                    dp[i]=1+dp[prev]
                    hsh[i]=prev

            if dp[i]>maxi:
                maxi=dp[i]
                last_i=i

        ans=[]
        while hsh[last_i]!=last_i:
            ans.append(nums[last_i])
            last_i=hsh[last_i]

        ans.append(nums[last_i])
        ans.reverse()

        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/largest-divisible-subset/)