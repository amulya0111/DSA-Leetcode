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

