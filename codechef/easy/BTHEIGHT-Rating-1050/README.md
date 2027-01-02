# BTHEIGHT - Rating 1050

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Height of Binary Tree

You are given a binary tree consisting of $N$ nodes. Your task is to find the height of the tree.

The height of a binary tree is defined as the number of edges on the longest path from its root to any leaf node.

A binary tree consisting of a single node has a height of $0$.

For example, the following binary tree has a height of $2$:

### Input Format
- The first line contains a single integer $N$, denoting the number of nodes in the binary tree.
- The next $N-1$ lines each contain two space-separated integers $p_i$ and $c_i$, followed by a character $R_i$, describing an edge of the tree:
- $p_i$ denotes the parent node.
- $c_i$ denotes the child node.
- $R_i$ is `L` if $c_i$ is the left child of $p_i$, and `R` if $c_i$ is the right child of $p_i$.
### Output Format

Print a single integer representing the height of the given binary tree.

### Constraints
- $1 \le N \le 10^4$
- $1 \le p_i, c_i \le 10^5$
- $p_i \ne c_i$
- $R_i$ is either `L` or `R`.
- All nodes have distinct labels.
- Each non-root node appears exactly once as a child.
- Each node has at most one left child and one right child.
- The given edges form a valid binary tree.
### Sample 1:
Input
Output
```
5
1 2 L
1 3 R
3 4 L
3 5 R
```
```
2
```
### Explanation:

The root of the binary tree is node $1$.

The longest root-to-leaf paths are $1 \rightarrow 3 \rightarrow 4$ and $1 \rightarrow 3 \rightarrow 5$.

Both paths contain $2$ edges. Therefore, the height of the binary tree is $2$.

## Solution

**Language:** Python  
**Runtime:** 0.03 s  
**Memory:** N/A  
**Submitted:** 2027-01-02T09:36:26.418Z  

```py
class Solution:
    def heightOfBinaryTree(self, root):
        if root is None:
            return -1
        return 1+ max(self.heightOfBinaryTree(root.left),self.heightOfBinaryTree(root.right))
```

---

[View on CodeChef](https://www.codechef.com/problems/BTHEIGHT)