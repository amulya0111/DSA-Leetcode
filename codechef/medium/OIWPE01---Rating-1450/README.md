# OIWPE01 - Rating 1450

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Chef Finds Common Subsequence

Chef has two text strings and wants to find the longest common subsequence between them. A subsequence is a sequence that can be derived from another sequence by deleting some characters without changing the order of the remaining characters. Chef wants to know the maximum length of such a subsequence that appears in both strings. Help Chef by writing a function that calculates this length efficiently.

## Function Declaration
### Function Name

$findLongestCommonSubsequence$ - This function calculates the length of the longest common subsequence between two text strings.

### Parameters
- $firstText$ (TextString): The first input string for comparison.
- $secondText$ (TextString): The second input string for comparison.
- Both strings consist of lowercase and/or uppercase English letters, with length up to 1000 characters.
### Return Value
- Returns an integerResult (int) representing the length of the longest common subsequence between $firstText$ and $secondText$.
- The output is a non-negative integer indicating the maximum number of characters that appear in both strings in the same order, but not necessarily consecutively.
## Input Format
- The first line contains a single integer $T$ — the number of test cases.
- Each test case consists of two lines: The first line contains the string $firstText$. The second line contains the string $secondText$.
## Output Format
- For each test case, print a single line containing the integerResult — the length of the longest common subsequence between $firstText$ and $secondText$.
- Help Chef by printing the exact length for each pair of strings.
## Constraints
- $1 \leq T \leq 100$
- $1 \leq |firstText|, |secondText| \leq 1000$
- Both firstText and secondText consist of only lowercase and/or uppercase English letters.
### Sample 1:
Input
Output

```
3
abcde
ace
xyz
xyz
hello
world
```

```
3
3
1
```

### Explanation:
- For "abcde" and "ace": common subsequence is "ace" with length 3.
- For "xyz" and "xyz": both strings are identical, so LCS length is 3.
- For "hello" and "world": common subsequence is "l" or "o" with length 1.
### Sample 2:
Input
Output

```
2
aaaaa
aaa
abcabcabc
abc
```

```
3
3
```

### Explanation:
- For "aaaaa" and "aaa": The longest common subsequence is "aaa" with length 3, as all three 'a's in the second string appear in the first string in order.
- For "abcabcabc" and "abc": The subsequence "abc" appears multiple times; the longest common subsequence length is 3.

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-29T14:57:58.002Z  

```py
def findLongestCommonSubsequence(firstText: str, secondText: str) -> int:
    n=len(firstText)
    m=len(secondText)
    prev=[0]*(m+1)
    dp=[0]*(m+1)
    for i in range(n-1,-1,-1):
        for j in range(m-1,-1,-1):
            if firstText[i]==secondText[j]:
                dp[j]= 1+prev[j+1]
            else:
                dp[j]= max(prev[j],dp[j+1])
        prev=dp[:]
    return prev[0]



```

---

[View on CodeChef](https://www.codechef.com/problems/OIWPE01)