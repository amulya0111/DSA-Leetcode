class Solution(object):
    def largestDivisibleSubset(self, nums):
        nums.sort()
        # n=len(nums)

        # dp=[1]*n
        # hsh=[i for i in range(n)]

        # maxi=1
        # last_i=0

        # for i in range(n):
        #     for prev in range(i):
        #         if nums[i]%nums[prev]==0 and 1+dp[prev]>dp[i]:
        #             dp[i]=1+dp[prev]
        #             hsh[i]=prev

        #     if dp[i]>maxi:
        #         maxi=dp[i]
        #         last_i=i

        # ans=[]
        # while hsh[last_i]!=last_i:
        #     ans.append(nums[last_i])
        #     last_i=hsh[last_i]

        # ans.append(nums[last_i])
        # ans.reverse()

        # return ans
        
        n=len(nums)
        # parent[i] stores the index of the previous element in the chain
        parent=[i for i in range(n)]
        dp=[1]*(n)
        maxi=1
        last=0
        for i in range(n):
            for prev in range(i):
                if nums[i]%nums[prev]==0 and dp[prev]+1>dp[i]:
                    dp[i]=1+dp[prev]

                    parent[i]=prev
            # Update the index where the longest subset ends
            if dp[i]>maxi:
                maxi=dp[i]
                last=i
                # basically maxi stores maximum dp and
                # last stores the new last element 
        # Reconstruct the actual subset using parent array
        ans=[]

        while parent[last]!=last:
            ans.append(nums[last])
            last=parent[last]

        ans.append(nums[last])

        return ans