# Wildcard Matching

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Given an input string (`s`) and a pattern (`p`), implement wildcard pattern matching with support for `'?'` and `'*'` where:

- '?' Matches any single character.
- '*' Matches any sequence of characters (including the empty sequence).

The matching should cover the  **entire**  input string (not partial).

 

Original
Python
 **Example 1:** 

```
Input: s = "aa", p = "a"
Output: false
Explanation: "a" does not match the entire string "aa".

```

 **Example 2:** 

```
Input: s = "aa", p = "*"
Output: true
Explanation: '*' matches any sequence.

```

 **Example 3:** 

```
Input: s = "cb", p = "?a"
Output: false
Explanation: '?' matches 'c', but the second letter is 'a', which does not match 'b'.

```

 

 **Constraints:** 

- 0 <= s.length, p.length <= 2000
- s contains only lowercase English letters.
- p contains only lowercase English letters, '?' or '*'.

## Solution

**Language:** Python  
**Runtime:** 483 ms (beats 42.08%)  
**Memory:** 44.5 MB (beats 5.14%)  
**Submitted:** 2026-12-02T16:37:36.320Z  

```py
class Solution(object):
    def isMatch(self, s, p):
        """
        :type s: str
        :type p: str
        :rtype: bool
        """
        n=len(s)
        m=len(p)
        def match(i,j,s,p,dp):
            # if both are exhausted
            if i<0 and j<0:
                return True
            if i<0 and j>=0:
                # if p is left , it has to be all stars 
                for k in range(j+1):
                    if p[k]=="*":
                        continue
                    else:
                        return False
                return True
            # if p is gone , nothing is left to be compared with OG s
            if i>=0 and j<0:
                return False
            if dp[i][j]!=-1:
                return dp[i][j]
            if p[j]=="?" or p[j]==s[i]:
                dp[i][j]= match(i-1,j-1,s,p,dp)
                return dp[i][j]
            if p[j]=="*":
                dp[i][j]= match(i-1,j,s,p,dp) or match(i,j-1,s,p,dp)
                return dp[i][j]
            return False

        dp=[[-1]*m for i in range(n)]
        return match(len(s)-1,len(p)-1,s,p,dp)

        # TABULATE 
        
```

---

[View on LeetCode](https://leetcode.com/problems/wildcard-matching/)