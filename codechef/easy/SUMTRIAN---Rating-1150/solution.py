# cook your dish here
t=int(input())
for _ in range(t):
    n=int(input())
    grid=[[0]*n for i in range(n)]
    for i in range(n):
        grid[i]=list(map(int,input().split()))
    def maxsum(i,j,grid):
        if i==len(grid):
            return 0
        down=grid[i][j]+maxsum(i+1,j,grid)
        right=grid[i][j]+maxsum(i+1,j+1,grid)
        return max(down,right)
    print(maxsum(0,0,grid))