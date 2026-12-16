class Solution(object):
    def longestStrChain(self, words):
        n=len(words)
        """
        :type words: List[str]
        :rtype: int
        """
        words.sort(key=len)
        # create func to compare
        def compare(w1,w2):
            n=len(w1)
            m=len(w2)
            if m-n!=1:
                return -1
            count=0
            i=0
            j=0
            while i<n and j<m:
                if w1[i]!=w2[j]:
                    count+=1
                    j+=1

                else:
                    i+=1
                    j+=1
                if count>1:
                    return -1
            return count+len(w2[j:])+len(w1[i:])
        dp=[1]*n
        for i in range(n):
            for prev in range(i):
                if compare(words[prev],words[i])==1:
                    dp[i]=max(dp[i],1+dp[prev])
        return max(dp)