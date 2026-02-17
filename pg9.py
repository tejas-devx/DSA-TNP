# There is a robot on an m x n grid. The robot is initially located at the top-left corner (i.e., grid[0][0]). The robot tries to move to the bottom-right corner (i.e., grid[m - 1][n - 1]). The robot can only move either down or right at any point in time.

# Given the two integers m and n, return the number of possible unique paths that the robot can take to reach the bottom-right corner.

# The test cases are generated so that the answer will be less than or equal to 2 * 109.

# solution1:
import math
class Solution:
    def uniquePaths(self,m:int,n:int)->int:
        return math.comb(m+n-2,n-1) 
#solution2:
def solveMath(m,n):
    import math
    return(math.comb(n+m-2,m-1))

def solveDP(m,n):
    from itertools import product
    dp = [[1]*n for i in range(m)]
    for i,j in product(range(1,m), range(1,n)):
        dp[i][j] = dp[i-1][j] +  dp[i][j-1]
    return(dp[-1][-1])

m,n = list(map(int, input().split()))
print(solveDP(m,n))
print(solveMath(m,n))