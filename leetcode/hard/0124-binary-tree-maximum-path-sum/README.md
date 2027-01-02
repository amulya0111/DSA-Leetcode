# Binary Tree Maximum Path Sum

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

A **path** in a binary tree is a sequence of nodes where each pair of adjacent nodes in the sequence has an edge connecting them. A node can only appear in the sequence **at most once**. Note that the path does not need to pass through the root.

The **path sum** of a path is the sum of the node's values in the path.

Given the `root` of a binary tree, return *the maximum **path sum** of any **non-empty** path*.

 

 **Example 1:** 

```
Input: root = [1,2,3]
Output: 6
Explanation: The optimal path is 2 -> 1 -> 3 with a path sum of 2 + 1 + 3 = 6.

```

 **Example 2:** 

```
Input: root = [-10,9,20,null,null,15,7]
Output: 42
Explanation: The optimal path is 15 -> 20 -> 7 with a path sum of 15 + 20 + 7 = 42.

```

 

 **Constraints:** 

- The number of nodes in the tree is in the range `[1, 3 * 104]`.
- `-1000 <= Node.val <= 1000`

## Solution

**Language:** Python  
**Runtime:** 25 ms (beats 53.55%)  
**Memory:** 25.5 MB (beats 19.67%)  
**Submitted:** 2027-01-02T11:14:38.070Z  

```py
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def maxPathSum(self, root):
        """
        important: remember to not take maxi as int, as it is immutable in functions
        """
        maxi=[float('-inf')]
        def height(root,maxi):
            if root is None:
                return 0
            l=max(0,height(root.left,maxi))
            r=max(0,height(root.right,maxi))
            maxi[0]=max(l+r+root.val,maxi[0])
            return max(l,r)+root.val
        height(root,maxi)
        return maxi[0]
```

---

[View on LeetCode](https://leetcode.com/problems/binary-tree-maximum-path-sum/)