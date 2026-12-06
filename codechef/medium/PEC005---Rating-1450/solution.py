# cook your dish here
t=int(input())
for _ in range(t):
    n=int(input())
    arr=list(map(int,input().split()))
    
    dp=[1]*n
    # hsh=[0]*n
    for i in range(n):
        for prev in range(i):
            if arr[i]>=arr[prev]:
                dp[i]=max(dp[i],1+dp[prev])
    print(max(dp))