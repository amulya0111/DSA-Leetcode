# Diameter of Binary Tree

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given the `root` of a binary tree, return *the length of the **diameter** of the tree*.

The **diameter** of a binary tree is the **length** of the longest path between any two nodes in a tree. This path may or may not pass through the `root`.

The **length** of a path between two nodes is represented by the number of edges between them.

 

 **Example 1:** 

```
Input: root = [1,2,3,4,5]
Output: 3
Explanation: 3 is the length of the path [4,2,1,3] or [5,2,1,3].

```

 **Example 2:** 

```
Input: root = [1,2]
Output: 1

```

 

 **Constraints:** 

- The number of nodes in the tree is in the range `[1, 104]`.
- `-100 <= Node.val <= 100`

## Solution

**Language:** Python  
**Runtime:** 15 ms (beats 82.00%)  
**Memory:** 26.4 MB (beats 40.33%)  
**Submitted:** 2027-01-02T10:34:51.001Z  

```py
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# def h(root):
#     if root is None:
#         return 0
#     return max(h(root.left),h(root.right))+1
class Solution(object):
    def diameterOfBinaryTree(self, root):
        maxi=[0]
        def h(root,maxi):
            if root is None:
                return 0
            lh=h(root.left,maxi)
            rh=h(root.right,maxi)
            maxi[0]=max(lh+rh,maxi[0])
            return max(lh,rh)+1
        h(root,maxi)
        return maxi[0]
```

---

[View on LeetCode](https://leetcode.com/problems/diameter-of-binary-tree/)