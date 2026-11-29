# cook your dish here
t=int(input())
for _ in range(t):
    n=int(input())
    grid=[[0]*n for i in range(n)]
    for i in range(n):
        grid[i]=list(map(int,input().split()))
    # def maxsum(i,j,grid):
    #     if i==len(grid):
    #         return 0
    #     down=grid[i][j]+maxsum(i+1,j,grid)
    #     right=grid[i][j]+maxsum(i+1,j+1,grid)
    #     return max(down,right)
    # print(maxsum(0,0,grid))
    
    n=len(grid)
    # tabulate
    # dp=[[0]*(n+1) for i in range(n+1)]
    # for i in range(n-1,-1,-1):
    #     for j in range(i,-1,-1):
    #         down=grid[i][j]+dp[i+1][j]
    #         right=grid[i][j]+dp[i+1][j+1]
    #         dp[i][j]=max(down,right)
    # print(dp[0][0])
    
    # optimize(try)
    prev=[0]*(n+1)
    dp=[0]*(n+1)
    for i in range(n-1,-1,-1):
        for j in range(i,-1,-1):
            down=grid[i][j]+dp[j]
            right=grid[i][j]+prev[j+1]
            dp[j]=max(down,right)
        prev=dp[:]
    print(prev[0])
    