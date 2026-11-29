# Triangle

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a `triangle` array, return  *the minimum path sum from top to bottom*.

For each step, you may move to an adjacent number of the row below. More formally, if you are on index `i` on the current row, you may move to either index `i` or index `i + 1` on the next row.

 

Original
Python
 **Example 1:** 

```
Input: triangle = [[2],[3,4],[6,5,7],[4,1,8,3]]
Output: 11
Explanation: The triangle looks like:
   2
  3 4
 6 5 7
4 1 8 3
The minimum path sum from top to bottom is 2 + 3 + 5 + 1 = 11 (underlined above).

```

 **Example 2:** 

```
Input: triangle = [[-10]]
Output: -10

```

 

 **Constraints:** 

- 1 <= triangle.length <= 200
- triangle[0].length == 1
- triangle[i].length == triangle[i - 1].length + 1
- -104 <= triangle[i][j] <= 104

 

 **Follow up:**  Could you do this using only `O(n)` extra space, where `n` is the total number of rows in the triangle?

## Solution

**Language:** Python  
**Runtime:** 5 ms (beats 35.39%)  
**Memory:** 12.6 MB (beats 92.32%)  
**Submitted:** 2026-11-29T13:09:44.540Z  

```py
class Solution(object):
    def minimumTotal(self, triangle):
        """
        :type triangle: List[List[int]]
        :rtype: int
        """
        n=len(triangle)
        prev=[0]*(n+1)
        dp=[0]*(n+1)
        for i in range(n-1,-1,-1):
            for j in range(i,-1,-1):
                down=triangle[i][j]+dp[j]
                right=triangle[i][j]+prev[j+1]
                dp[j]=min(right,down)
            prev=dp[:]
        return prev[0]
```

---

[View on LeetCode](https://leetcode.com/problems/triangle/)