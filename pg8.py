#Write a program to implement the fib series with recursion.
# Input: 10
# Output: 0 1 1 2 3 5 8 13 21 34

#Solution1:

# def fib(n):
#     if n==0:
#         return 0
#     elif n==1:
#         return 1
#     else:
#         return fib(n-1)+fib(n-2)
# print(fib(10))


#Solution2:
import sys
sys.setrecursionlimit(1000000)

arr = {0:0,1:1}

def fib(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        if n in arr:
            return arr[n]
        arr[n] = fib(n-1)+fib(n-2)
        print(arr)
        return arr[n]
print(fib(10))