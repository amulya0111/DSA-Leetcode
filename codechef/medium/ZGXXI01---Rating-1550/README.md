# ZGXXI01 - Rating 1550

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Chef Validates Wildcard

Chef has a text string and a pattern that may contain wildcard characters. Chef wants to determine if the entire text string matches the pattern according to specific wildcard rules. The pattern supports two special characters: $?$ which matches any single character, and $*$ which matches any sequence of characters (including an empty sequence). Help Chef implement a function to verify if the given text string matches the pattern completely.

## Function Declaration
### Function Name

$matchesPattern$ - This function determines if a given text string matches a pattern that may include wildcard characters.

### Parameters
- $inputString$ (string): The text string to be matched against the pattern.
- $pattern$ (string): The pattern string that may contain wildcard characters such as $?$ and $*$.
### Return Value
- Returns a boolean ($isMatchResult$).
- $true$ if the $inputString$ matches the $pattern$ according to wildcard matching rules; otherwise, $false$.
- The output is a simple true/false indication of pattern matching success.
## Input Format
- The first line contains a single integer $T$ — the number of test cases.
- Each test case consists of two lines: The first line contains the text string inputString. The second line contains the pattern pattern.
## Output Format
- For each test case, print a single line containing $true$ if Chef’s text string matches the pattern entirely; otherwise, print $false$.
## Constraints
- $1 \leq T \leq 10^{5}$
- $0 \leq |inputString|, |pattern| \leq 2000$
- inputString contains only lowercase English letters.
- pattern contains only lowercase English letters, $?$, or $*$.
### Sample 1:
Input
Output

```
5
abcde
abcde
abcde
a?c*e
abcde
 *?* ?*
abcde
? *?* ?
abcde
abc?*
```

```
true
true
true
true
true
```

### Explanation:
- T1: Exact match "abcde" vs "abcde" ? true.
- T2: '?' matches 'b', '' matches "de" in "a?ce" vs "abcde" ? true.
- T3: '' matches "abc", '?' matches 'd', '' matches 'e' in "??*" vs "abcde" ? true.
- T4: '?' matches 'a', '' matches "bc", '?' matches 'd', '' matches 'e' in "???" vs "abcde" ? true.
- T5: '?' matches 'e' in "abc?" vs "abcde", '' matches empty ? true.
### Sample 2:
Input
Output

```
4
a
*
a
?
ab
?*
ab
*?c
```

```
true
true
true
false
```

### Explanation:
- T1: Pattern '' matches any string, so 'a' matches '', output true.
- T2: Pattern '?' matches exactly one character, so 'a' matches '?', output true.
- T3: Pattern '?*' means one character followed by any sequence, 'ab' fits as 'a' + 'b', output true.
- T4: Pattern '*?c' requires string ending with 'c', 'ab' does not, output false.
### Sample 3:
Input
Output

```
3
xyz
x*z
xyz
x?z
xyz
x*y
```

```
true
true
false
```

### Explanation:
- T1: Pattern "xz" matches "xyz" because '' matches "y".
- T2: Pattern "x?z" matches "xyz" as '?' matches exactly one character 'y'.
- T3: Pattern "x*y" does not match "xyz" since the string ends with 'z', not 'y'.

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-02T17:04:40.187Z  

```py
def matchesPattern(s, p):
    # SINGLE-ARRAY OPTIMIZATION
    n=len(s)
    m=len(p)
    prev=[-1]*(m+1)
    dp=[-1]*(m+1)
    for i in range(n+1):
        for j in range(m+1):
            # as it is a 1 based indexing , the <0 ==0 base cases will increment 
            # if both are exhausted
            if i==0 and j==0:
                dp[j]= True
                continue
            if i==0 and j>0:
                # if p is left , it has to be all stars                                               
                dp[j]= True
                for k in range(1,j+1):
                    if p[k-1]=="*":
                        continue
                    else:
                        dp[j]= False
                        break
                
                continue
            # if p is gone , nothing is left to be compared with OG s
            if i>0 and j==0:
                dp[j]= False
                continue
            if p[j-1]=="?" or p[j-1]==s[i-1]:
                dp[j]= prev[j-1]
                continue
            if p[j-1]=="*":
                dp[j]= prev[j] or dp[j-1]
                continue                  
            else :
                dp[j]=False
                continue
        prev=dp[:]
    return prev[m]


```

---

[View on CodeChef](https://www.codechef.com/problems/ZGXXI01)