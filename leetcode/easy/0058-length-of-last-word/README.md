# Length of Last Word

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string `s` consisting of words and spaces, return  *the length of the  **last**  word in the string.* 

A  **word**  is a maximal substring consisting of non-space characters only.

 

Original
Python
 **Example 1:** 

```
Input: s = "Hello World"
Output: 5
Explanation: The last word is "World" with length 5.

```

 **Example 2:** 

```
Input: s = "   fly me   to   the moon  "
Output: 4
Explanation: The last word is "moon" with length 4.

```

 **Example 3:** 

```
Input: s = "luffy is still joyboy"
Output: 6
Explanation: The last word is "joyboy" with length 6.

```

 

 **Constraints:** 

- 1 <= s.length <= 104
- s consists of only English letters and spaces ' '.
- There will be at least one word in s.

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 12.7 MB (beats 8.98%)  
**Submitted:** 2026-11-28T17:40:50.971Z  

```py
class Solution(object):
    def lengthOfLastWord(self,s):
        s=s.strip()
        count=0
        for i in range(len(s)-1,-1,-1):
            if s[i]==" ":
                break
            count+=1
        return count
```

---

[View on LeetCode](https://leetcode.com/problems/length-of-last-word/)