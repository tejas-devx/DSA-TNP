# Given an amount and the denominations of coins available, determine how many ways, change can be made for amount. There is a limitless supply of each coin type.
# Amount = 10
# denominations = [1,2,3]

# Output: 14

def solve(coins,amount,dn):
    if amount == 0:
        return(1)
    if dn == 0:
        return(0)
    if coins[dn-1] > amount:
        return solve(coins,amount, dn-1)
    return solve(coins,amount-coins[dn-1],dn) + solve(coins,amount,dn-1)

coins = [1,2,3]
amount = 10
print(solve(coins,amount,len(coins)))

    