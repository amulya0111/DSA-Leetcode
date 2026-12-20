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