# Buy and Sell stock at most twice where the second buy happens after the first sale

# Example:

# Input: [310,337,275,260,270,290,230,255,250]
# Output: 57

# Input: [12,11,13,9,12,8,14,13,15]
# output: 10

#Solution1:
def purchase(stockData):
    minSoFar = stockData[0]
    Forward = [0]
    for i in stockData:
        if i < minSoFar:
            minSoFar = i
        Forward.append(max(i-minSoFar,Forward[-1]))
    maxProfit = max(Forward)
    print(Forward)
    
    maxSoFar = -float('inf')
    for i in range(len(stockData)-1,-1,-1):
        maxSoFar = max(maxSoFar,stockData[i])
        maxProfit = max(maxProfit,maxSoFar-stockData[i]+Forward[i])
    return(maxProfit)

stockData = [12,11,13,9,12,8,14,13,15]
print(purchase(stockData))