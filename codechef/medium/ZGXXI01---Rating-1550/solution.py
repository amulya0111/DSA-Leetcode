def matchesPattern(s, p):
    # SINGLE-ARRAY OPTIMIZATION
    n=len(s)
    m=len(p)
    prev=[-1]*(m+1)
    dp=[-1]*(m+1)
    for i in range(n+1):
        for j in range(m+1):
            # as it is a 1 based indexing , the <0 ==0 base cases will increment 
            # if both are exhausted
            if i==0 and j==0:
                dp[j]= True
                continue
            if i==0 and j>0:
                # if p is left , it has to be all stars                                               
                dp[j]= True
                for k in range(1,j+1):
                    if p[k-1]=="*":
                        continue
                    else:
                        dp[j]= False
                        break
                
                continue
            # if p is gone , nothing is left to be compared with OG s
            if i>0 and j==0:
                dp[j]= False
                continue
            if p[j-1]=="?" or p[j-1]==s[i-1]:
                dp[j]= prev[j-1]
                continue
            if p[j-1]=="*":
                dp[j]= prev[j] or dp[j-1]
                continue                  
            else :
                dp[j]=False
                continue
        prev=dp[:]
    return prev[m]

