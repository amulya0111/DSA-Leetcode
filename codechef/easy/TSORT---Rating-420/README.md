# TSORT - Rating 420

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Simple Sorting

Given a list of numbers, you have to sort them in non decreasing order.

### Input Format
- The first line contains a single integer, $N$, denoting the number of integers in the list.
- The next $N$ lines contain a single integer each, denoting the elements of the list.
### Output Format

Output $N$ lines, containing one integer each, in non-decreasing order.

### Constraints
- $1 \leq N \leq 10^6$
- $0 \leq$ elements of the list $\leq 10^6$
### Sample 1:
Input
Output

```
5
5
3
6
7
1
```

```
1
3
5
6
7
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-28T17:47:27.359Z  

```py
import sys

def main():
    # Read all inputs from standard input at once for speed
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    v = [int(x) for x in input_data[1:n+1]]

    # Sort the list in non-decreasing order
    v.sort()

    # Print each element on a new line
    print('\n'.join(map(str, v)))

if __name__ == '__main__':
    main()
```

---

[View on CodeChef](https://www.codechef.com/problems/TSORT)