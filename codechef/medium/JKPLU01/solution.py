def calculateMaxProfit(stockPrices: list[int], transactionFee: int) -> int:
    n=len(stockPrices)
    buy=sell=0
    # remember we gotta go in reverse loop
    for i in range(n-1,-1,-1):
        buy=max(buy,sell-stockPrices[i])
        sell=max(sell,buy+stockPrices[i]-transactionFee)
    return buy