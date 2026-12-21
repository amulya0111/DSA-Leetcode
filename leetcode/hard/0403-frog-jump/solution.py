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