class Solution(object):
    def calculateScore(self, word, chars, limits):
        """
        :type word: str
        :type chars: str
        :type limits: List[int]
        :rtype: int
        """
        n=len(chars)
        dic={}
        count=0
        for i in range(n):
            dic[chars[i]]=limits[i]
        for ch in word:
            if not dic.get(ch) or dic[ch]==0:
                continue
            else:
                dic[ch]-=1
                count+=1
        return count