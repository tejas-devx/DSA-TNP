# Buy and sell stock.
# Given a list of ending bell stock prices for n days, compute the maximum profit from buying on a day and selling on any day after the buy operation.
# Example:
# Input: [215, 265, 250, 200, 240, 260, 230]
# Output: 60

prices = list(map(int, input("Enter prices: ").split()))
min_price = prices[0]
max_profit = 0

for price in prices:
    if price < min_price:
        min_price = price
    else:
        profit = price - min_price
        if profit > max_profit:
            max_profit = profit

print("Maximum Profit =", max_profit)
