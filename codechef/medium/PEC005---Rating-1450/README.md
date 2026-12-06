# PEC005 - Rating 1450

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Longest Increasing Subsequence

The longest Increasing Subsequence (LIS) problem is to find the length of the longest subsequence of a given sequence such that all elements of the subsequence are sorted in non-decreasing order. That is, it should be in increasing order, but we can have equal elements as well.

### Input:

The first line of input contains a number T, which is the number of Test Cases. The second line contains a number N which is the size of the array. The next line contains N space separated integers.

### Output:

Output the length of longest increasing subsequence.

### Constraints
- $1 \leq T \leq 20$
- $1 \leq N \leq 100$
- $-10^9 \leq A[i] \leq 10^9$ where A[i] is the array element
### Sample 1:
Input
Output

```
1
9
10 22 9 33 21 50 41 60 80

```

```
6
```

### Explanation:

LIS is {10,22,33,50,60,80}

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-06T17:52:25.134Z  

```py
# cook your dish here
t=int(input())
for _ in range(t):
    n=int(input())
    arr=list(map(int,input().split()))
    
    dp=[1]*n
    # hsh=[0]*n
    for i in range(n):
        for prev in range(i):
            if arr[i]>=arr[prev]:
                dp[i]=max(dp[i],1+dp[prev])
    print(max(dp))
```

---

[View on CodeChef](https://www.codechef.com/problems/PEC005)