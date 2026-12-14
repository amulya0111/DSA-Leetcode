# Tallest Billboard

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

You are installing a billboard and want it to have the largest height. The billboard will have two steel supports, one on each side. Each steel support must be an equal height.

You are given a collection of `rods` that can be welded together. For example, if you have rods of lengths `1`, `2`, and `3`, you can weld them together to make a support of length `6`.

Return  *the largest possible height of your billboard installation*. If you cannot support the billboard, return `0`.

 

Original
Python
 **Example 1:** 

```
Input: rods = [1,2,3,6]
Output: 6
Explanation: We have two disjoint subsets {1,2,3} and {6}, which have the same sum = 6.

```

 **Example 2:** 

```
Input: rods = [1,2,3,4,5,6]
Output: 10
Explanation: We have two disjoint subsets {2,3,5} and {4,6}, which have the same sum = 10.

```

 **Example 3:** 

```
Input: rods = [1,2]
Output: 0
Explanation: The billboard cannot be supported, so we return 0.

```

 

 **Constraints:** 

- 1 <= rods.length <= 20
- 1 <= rods[i] <= 1000
- sum(rods[i]) <= 5000

## Solution

**Language:** Python  
**Runtime:** 540 ms (beats 19.35%)  
**Memory:** 13.8 MB (beats 19.35%)  
**Submitted:** 2026-12-14T10:32:32.042Z  

```py
class Solution(object):
    def tallestBillboard(self, rods):
        """
        :type rods: List[int]
        :rtype: int
        """
        
        # # as we are given one line as hint , we can either put rod in 1st , or in 2nd or dicard it 
        # def find(first,second,i,rods,ans):
        #     if first==second:
        #         ans=max(ans,first)
        #     if i==len(rods):
        #         return ans 
        #     infirst=find(first+rods[i],second,i+1,rods,ans)
        #     insecond=find(first,second+rods[i],i+1,rods,ans)
        #     discard=find(first,second,i+1,rods,ans)
        #     return max(infirst,insecond,discard,ans)
        # return find(0,0,0,rods,0)

        # TABULATION
        n=len(rods)
        total=sum(rods)
        dp=[[-1]*(total+1) for i in range(n+1)]
        # only at 0,0 will be zero bcz only that one is valid , like if we dont take any rod 
        dp[0][0]=0

        

        # we will find next from prev
        for i in range(n):
            r=rods[i]
            for diff in range(total+1):
                # if curr dp is invalid i.e. -1 i.e. such difference doesnt exist 
                if dp[i][diff]==-1:
                    continue
                # to represent the prev taller height:
                h=dp[i][diff]

                # INFIRST
                # if we insert rod in taller height , diff will increase
                newdiff=diff+r
                # height will also increase 
                newh=h+r
                dp[i+1][newdiff]=max(dp[i+1][newdiff],newh)
                # INSECOND
                # if we insert rod in smaller height , diff may increase or decrease 
                newdiff=abs(diff-r)
                # old height or come to smaller's height and increase r 
                newh=max(h,abs(h-diff+r))
                dp[i+1][newdiff]=max(dp[i+1][newdiff],newh)
                # DISCARD
                # just maximize the current dp with prev height i.e we still be having our prev height and the diff is processed (not-1)
                dp[i+1][diff]=max(dp[i+1][diff],h)
                
        return dp[n][0]
        # we are finding the max height in every difference , after entire loop , we need answer in difference 0 at end 


```

---

[View on LeetCode](https://leetcode.com/problems/tallest-billboard/)