# Frog Jump

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

A frog is crossing a river. The river is divided into some number of units, and at each unit, there may or may not exist a stone. The frog can jump on a stone, but it must not jump into the water.

Given a list of `stones` positions (in units) in sorted **ascending order**, determine if the frog can cross the river by landing on the last stone. Initially, the frog is on the first stone and assumes the first jump must be `1` unit.

If the frog's last jump was `k` units, its next jump must be either `k - 1`, `k`, or `k + 1` units. The frog can only jump in the forward direction.

 

Original
Python
 **Example 1:** 

```
Input: stones = [0,1,3,5,6,8,12,17]
Output: true
Explanation: The frog can jump to the last stone by jumping 1 unit to the 2nd stone, then 2 units to the 3rd stone, then 2 units to the 4th stone, then 3 units to the 6th stone, 4 units to the 7th stone, and 5 units to the 8th stone.

```

 **Example 2:** 

```
Input: stones = [0,1,2,3,4,8,9,11]
Output: false
Explanation: There is no way to jump to the last stone as the gap between the 5th and 6th stone is too large.

```

 

 **Constraints:** 

- `2 <= stones.length <= 2000`
- `0 <= stones[i] <= 231 - 1`
- `stones[0] == 0`
- `stones` is sorted in a strictly increasing order.

## Solution

**Language:** Python  
**Runtime:** 386 ms (beats 11.58%)  
**Memory:** 46.3 MB (beats 5.02%)  
**Submitted:** 2026-12-21T15:21:23.798Z  

```py
class Solution(object):
    def canCross(self, stones):
        """
        :type stones: List[int]
        :rtype: bool
        """
        n=len(stones)
        dic={}
        for i in range(len(stones)):
            dic[stones[i]]=i
        dp=[[None]*(n+1) for i in range(n)]
        # need to reach the last stone 
        def find(ind,lastjump,nums,dic,dp):
            if ind==len(nums)-1:
                dp[ind][lastjump]=True
                return True 
            if ind>=len(nums):
                return False        
            
            if dp[ind][lastjump]!=None:
                return dp[ind][lastjump]     
            for k in [lastjump-1,lastjump,lastjump+1]:
                if k>0:
                    jump=nums[ind]+k
                    if jump in dic:
                        nextind=dic[jump]      
                        if find(nextind,k,nums,dic,dp):
                            dp[ind][lastjump]=True
                            return True
            dp[ind][lastjump]=False
            return False
            
        if stones[1]!=1:
            return False    
        return find(1,1,stones,dic,dp)
        # dimaaag ka bhang bhosdaaaaaaaaaaaaaaaaaaaaaaaaaaaa
```

---

[View on LeetCode](https://leetcode.com/problems/frog-jump/)