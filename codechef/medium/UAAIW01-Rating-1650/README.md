# UAAIW01 - Rating 1650

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Chef Finds Divisible Subset

Chef has a set of distinct positive integers and wants to find the largest subset from this set with a special property: for every pair of integers $(a, b)$ in the subset, either $a$ divides $b$ or $b$ divides $a$. Chef wants such a subset with the maximum possible number of elements, listed in descending order.

Several subsets can share the maximum size. In that case Chef wants the one that is lexicographically smallest when written in descending order, which means the one with the smallest largest element. If that also ties, it is the one with the smallest second-largest element, and so on.

## Function Declaration
### Function Name

$findLargestDivisibleSubset$ - This function finds the largest subset of the given numbers where for every pair $(a, b)$ in the subset, either $a$ divides $b$ or $b$ divides $a$.

### Parameters
- $inputNumbers$: A reference to a vector of integers representing the input set of numbers.
- The input contains distinct positive integers with no guaranteed order.
### Return Value
- Returns a list containing the largest divisible subset.
- The returned subset is sorted in descending order.
- If several largest subsets exist, return the one that is lexicographically smallest in descending order (see above).
## Constraints
- $1 \leq N \leq 1000$
- $1 \leq \text{inputNumbers}[i] \leq 2 \times 10^{9}$
- All integers in $inputNumbers$ are unique.
## Input Format
- The first line contains a single integer $T$ — the number of test cases.
- For each test case:
- The first line contains an integer $N$ — the size of Chef's number array.
- The second line contains $N$ space-separated integers representing Chef's number array.
## Output Format
- For each test case, print a single line containing the elements of the largest divisible subset in descending order, separated by spaces.
- If several largest subsets exist, print the one that is lexicographically smallest in descending order.
### Sample 1:
Input
Output
```
2
5
1 3 6 24 36
4
2 5 10 20
```
```
24 6 3 1
20 10 2
```
### Explanation:
- In the first test case, 24 and 36 do not divide each other, so they cannot both be chosen. {1, 3, 6, 24} and {1, 3, 6, 36} both have size 4. Written in descending order, 24 6 3 1 is smaller than 36 6 3 1.
- In the second test case, 2 and 5 do not divide each other. {2, 10, 20} and {5, 10, 20} both have size 3. They tie on 20 and 10, and 2 < 5, so the answer is 20 10 2.
### Sample 2:
Input
Output
```
3
3
1 2 3
6
1 2 4 8 16 32
5
3 5 15 30 60
```
```
2 1
32 16 8 4 2 1
60 30 15 3
```
### Explanation:
- For [1, 2, 3], both {1, 2} and {1, 3} have size 2. 2 1 is smaller than 3 1.
- For [1, 2, 4, 8, 16, 32], every number divides the next one, so the whole array is the answer.
- For [3, 5, 15, 30, 60], {3, 15, 30, 60} and {5, 15, 30, 60} both have size 4. The answer ends with 3 because 3 < 5.
### Sample 3:
Input
Output
```
1
7
7 14 28 56 112 224 448
```
```
448 224 112 56 28 14 7
```
### Explanation:
- Each number divides the next one, so the whole array is the largest divisible subset.
- Printed in descending order: 448 224 112 56 28 14 7.

## Solution

**Language:** Python  
**Runtime:** 0.12 s  
**Memory:** N/A  
**Submitted:** 2026-12-20T15:42:14.612Z  

```py
def findLargestDivisibleSubset(nums):
    nums.sort()

    n=len(nums)
    dp=[1]*n
    ans=[(x,) for x in nums]

    for i in range(n):
        for prev in range(i):
            if nums[i]%nums[prev]==0:
                if dp[prev]+1>dp[i]:
                    dp[i]=dp[prev]+1
                    ans[i]=(nums[i],)+ans[prev]

                elif dp[prev]+1==dp[i]:
                    temp=(nums[i],)+ans[prev]

                    if temp<ans[i]:
                        ans[i]=temp

    maxi=max(dp)
    result=None

    for i in range(n):
        if dp[i]==maxi:
            if result is None or ans[i]<result:
                result=ans[i]

    return list(result)
```

---

[View on CodeChef](https://www.codechef.com/problems/UAAIW01)