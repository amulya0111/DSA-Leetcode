# HBBTREE - Rating 1250

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Height Balanced Binary Tree

Given a connected binary tree with **N** nodes, determine if it is height-balanced. (**Note:** A binary tree is height-balanced if the depth of the two subtrees of every node never differs by more than one.)

For example, the following binary tree is height balanced:

### Input Format
- The first line of the input contains a single integer $N$ — the number of nodes in the binary tree.
- Next $N - 1$ lines contain three space separated characters $p_i, c_i, R_i$, describing the tree with edge informations - $p_i$ is an integer denoting the parent node of the $i$th edge, $c_i$ is child node, and the letter $R_i$ denotes whether the child is left child or right child, it's value is `L` if $c_i$ is left child of $p_i$, else `R`.
### Output Format

Output on the single line, `YES` if the tree is height balanced, else `NO`.

### Constraints
- $1 \leq N \leq 10000$
- $1 \leq p_i, c_i \leq 100000$
- $R_i$ = `L` or `R`
- All $p_i$'s and $c_i$'s are distinct.
### Sample 1:
Input
Output
```
8
6 1 L
7 6 L
7 8 R
10 7 L
10 14 R
14 13 L
14 15 R
```
```
YES
```

## Solution

**Language:** Python  
**Runtime:** 0.04 s  
**Memory:** N/A  
**Submitted:** 2027-01-02T09:49:28.661Z  

```py
# class Node:
#     def __init__(self, val):
#         self.val = val
#         self.left = None
#         self.right = None
class Solution:
    def isHeightBalanced(self, root):
        def isBalanced(root):
            if root is None:
                return True
            def height(root):
                if root is None:
                    return 0
                return 1+max(height(root.left),height(root.right))
            lefth=height(root.left)
            righth=height(root.right)
            if abs(lefth-righth)>1:
                return False 
            left=isBalanced(root.left)
            right=isBalanced(root.right)
            if not left or not right:
                return False
            return True
        if isBalanced(root):
            print("YES")
        else:
            print("NO")
```

---

[View on CodeChef](https://www.codechef.com/problems/HBBTREE)