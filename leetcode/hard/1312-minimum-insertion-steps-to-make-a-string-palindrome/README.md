# Minimum Insertion Steps to Make a String Palindrome

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Given a string `s`. In one step you can insert any character at any index of the string.

Return *the minimum number of steps* to make `s` palindrome.

A  **Palindrome String**  is one that reads the same backward as well as forward.

 

Original
Python
 **Example 1:** 

```
Input: s = "zzazz"
Output: 0
Explanation: The string "zzazz" is already palindrome we do not need any insertions.

```

 **Example 2:** 

```
Input: s = "mbadm"
Output: 2
Explanation: String can be "mbdadbm" or "mdbabdm".

```

 **Example 3:** 

```
Input: s = "leetcode"
Output: 5
Explanation: Inserting 5 characters the string becomes "leetcodocteel".

```

 

 **Constraints:** 

- `1 <= s.length <= 500`
- `s` consists of lowercase English letters.

## Solution

**Language:** Python  
**Runtime:** 638 ms (beats 59.41%)  
**Memory:** 11.9 MB (beats 98.02%)  
**Submitted:** 2026-12-28T12:53:01.942Z  

```py
class Solution(object):
    def minInsertions(self, s):
        """
        :type s: str
        :rtype: int
        """
        p=s[::][::-1]
        # def sp(i,j,s,p):
        #     if i==-1 or j==-1:
        #         return 0
        #     if s[i]==p[j]:
        #         return sp(i-1,j-1,s,p)
        #     return 1+sp(i-1,j-1,s,p)
        n=len(s)
        # return sp(n-1,n-1,s,p)

        # # recursive
        # def lcs(i,j,s,p):
        #     if i==-1 or j==-1:
        #         return 0
        #     if s[i]==p[j]:
        #         return 1+lcs(i-1,j-1,s,p)
        #     return max(lcs(i-1,j,s,p),lcs(i,j-1,s,p))
        # return n-lcs(n-1,n-1,s,p)

        # # tabulate
        # dp=[[0]*(n+1) for i in range(n+1)]
        # for i in range(n-1,-1,-1):
        #     for j in range(n-1,-1,-1):
        #         if s[i]==p[j]:
        #             dp[i][j]=1+dp[i+1][j+1]
        #         else:
        #             dp[i][j]=max(dp[i+1][j],dp[i][j+1])
        # return n-dp[0][0]

        # singleeeeeeeeeee arrrrrayyyyyyyyyy wooooohoooooooo
        dp=[0]*(n+1)
        prev=[0]*(n+1)

        for i in range(n-1,-1,-1):
            for j in range(n-1,-1,-1):
                if s[i]==p[j]:
                    dp[j]=1+prev[j+1]
                else:
                    dp[j]=max(prev[j],dp[j+1])
            prev=dp[:]
        return n-prev[0]
```

---

[View on LeetCode](https://leetcode.com/problems/minimum-insertion-steps-to-make-a-string-palindrome/)