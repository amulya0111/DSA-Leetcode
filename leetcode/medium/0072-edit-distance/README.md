# Edit Distance

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given two strings `word1` and `word2`, return  *the minimum number of operations required to convert `word1` to `word2`*.

You have the following three operations permitted on a word:

- Insert a character
- Delete a character
- Replace a character

 

Original
Python
 **Example 1:** 

```
Input: word1 = "horse", word2 = "ros"
Output: 3
Explanation: 
horse -> rorse (replace 'h' with 'r')
rorse -> rose (remove 'r')
rose -> ros (remove 'e')

```

 **Example 2:** 

```
Input: word1 = "intention", word2 = "execution"
Output: 5
Explanation: 
intention -> inention (remove 't')
inention -> enention (replace 'i' with 'e')
enention -> exention (replace 'n' with 'x')
exention -> exection (replace 'n' with 'c')
exection -> execution (insert 'u')

```

 

 **Constraints:** 

- 0 <= word1.length, word2.length <= 500
- word1 and word2 consist of lowercase English letters.

## Solution

**Language:** Python  
**Runtime:** 90 ms (beats 45.40%)  
**Memory:** 15.3 MB (beats 79.03%)  
**Submitted:** 2026-12-01T16:52:53.325Z  

```py
class Solution(object):
    def minDistance(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: int
        """
        # # RECURSIVE
        # def find(i,j,word1,word2):
        #     if i==len(word1):
        #         return len(word2)-j
        #     if j==len(word2):
        #         return len(word1)-i
        #     if word1[i]==word2[j]:
        #         return 0+find(i+1,j+1,word1,word2)
        #     insert= find(i,  j+1,word1,word2)
        #     delete= find(i+1,j  ,word1,word2)
        #     replace=find(i+1,j+1,word1,word2)
        #     return 1+ min(insert,delete,replace)
        # return find(0,0,word1,word2)


        # TABULATEE
        n=len(word1)
        m=len(word2)

        dp=[[0]*(m+1) for i in range(n+1)]

        for i in range(n+1):
            dp[i][0]=i

        for j in range(m+1):
            dp[0][j]=j

        for i in range(1,n+1):
            for j in range(1,m+1):
                if word1[i-1]==word2[j-1]:
                    dp[i][j]=dp[i-1][j-1]
                else:
                    dp[i][j]=1+min(
                        dp[i][j-1],
                        dp[i-1][j],
                        dp[i-1][j-1]
                    )

        return dp[n][m]
```

---

[View on LeetCode](https://leetcode.com/problems/edit-distance/)