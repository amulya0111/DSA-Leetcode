# Longest Palindromic Subsequence

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a string `s`, find *the longest palindromic **subsequence** 's length in* `s`.

A **subsequence** is a sequence that can be derived from another sequence by deleting some or no elements without changing the order of the remaining elements.

 

Original
Python
 **Example 1:** 

```
Input: s = "bbbab"
Output: 4
Explanation: One possible longest palindromic subsequence is "bbbb".

```

 **Example 2:** 

```
Input: s = "cbbd"
Output: 2
Explanation: One possible longest palindromic subsequence is "bb".

```

 

 **Constraints:** 

- `1 <= s.length <= 1000`
- `s` consists only of lowercase English letters.

## Solution

**Language:** Python  
**Runtime:** 1732 ms (beats 25.10%)  
**Memory:** 33.4 MB (beats 24.67%)  
**Submitted:** 2026-12-26T15:11:16.208Z  

```py
class Solution(object):
    def longestPalindromeSubseq(self, s):
        """
        :type s: str
        :rtype: int
        """
        p=s[::][::-1]
        n=len(s)
        m=len(p)
        # # recursive
        # def check(i,j,s,p):
        #     if i==-1 or j==-1:
        #         return 0
        #     if s[i]==p[j]:
        #         return 1+check(i-1,j-1,s,p)
        #     return max(check(i-1,j-1,s,p),check(i-1,j,s,p),check(i,j-1,s,p))
        # return check(n-1,m-1,s,p)

        # tabulated
        dp=[[0]*(m+1) for i in range(n+1)]
        for i in range(n-1,-1,-1):
            for j in range(m-1,-1,-1):
                if s[i]==p[j]:
                    dp[i][j]=1+dp[i+1][j+1]
                else:
                    dp[i][j]=max(dp[i+1][j+1],dp[i+1][j],dp[i][j+1])
        return dp[0][0]
```

---

[View on LeetCode](https://leetcode.com/problems/longest-palindromic-subsequence/)