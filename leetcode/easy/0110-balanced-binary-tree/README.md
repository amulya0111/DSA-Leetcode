# Balanced Binary Tree

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a binary tree, determine if it is **height-balanced**.

 

 **Example 1:** 

```
Input: root = [3,9,20,null,null,15,7]
Output: true

```

 **Example 2:** 

```
Input: root = [1,2,2,3,3,null,null,4,4]
Output: false

```

 **Example 3:** 

```
Input: root = []
Output: true

```

 

 **Constraints:** 

- The number of nodes in the tree is in the range `[0, 5000]`.
- `-104 <= Node.val <= 104`

## Solution

**Language:** Python  
**Runtime:** 28 ms (beats 5.80%)  
**Memory:** 18 MB (beats 7.56%)  
**Submitted:** 2027-01-01T17:19:26.415Z  

```py
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isBalanced(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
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
        left=self.isBalanced(root.left)
        right=self.isBalanced(root.right)
        if not left or not right:
            return False
        return True
```

---

[View on LeetCode](https://leetcode.com/problems/balanced-binary-tree/)