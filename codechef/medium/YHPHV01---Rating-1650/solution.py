

def calculateMaxProfit(k, prices):
    n=len(prices)
    # dp=[0]*(2*maxTransactions+2)
    # for i in range(n-1,-1,-1):
    #     for txn in range(2*maxTransactions-1,-1,-1):
    #         if txn%2==0:
    #         # buy
    #             pick=-stockPrices[i]+dp[txn+1]
    #             notpick=0+dp[txn]
    #         else:
    #             # sell
    #             pick=stockPrices[i]+dp[txn+1]
    #             notpick=0+dp[txn]
    #         dp[txn]=max(pick,notpick)
    # return dp[0]
    
    if k>n//2:
        maxprofit=0
        for i in range(1,n):
            if prices[i]>prices[i-1]:
                maxprofit+=prices[i]-prices[i-1]
        return maxprofit
    buy=[float('-inf')]*(k+1)
    sell=[0]*(k+1)
    for price in prices:
        for txn in range(1,k+1):
            buy[txn]=max(buy[txn],sell[txn-1]-price)
            sell[txn]=max(sell[txn],buy[txn]+price)
    return sell[k]