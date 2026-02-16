# 1. Enumerate Primes to N
# Input: 10
# Output: 2 3 5 7

#solution1:
# def enumerateprimes(n):
#     primes = []

#     for num in range(2, n + 1):
#         prime = True
#         for i in range(2, num):
#             if num % i == 0:
#                 prime = False
#                 break
#         if prime:
#             primes.append(num)

#     return primes



# print(enumerateprimes(20))

#2. Find the number of primes till 1,000,000
#solution2:
N = int(input())
isprime = [True]*(N+1)
isprime[0] = False
isprime[1] = False
primes = [2]
for i in range(3,N+1,2):
    if isprime[i]:
        primes.append(i)
        for j in range(i,N+1, i):
            isprime[j] = False
print(*primes)

#solution3:
def fasterPrimesTo(n):
    size = int(0.5*(n-3))+1
    primes = [2]
    isPrime = [True]*(size)
    for i in range(0,size):
        if(isPrime[i]):
            p = (i*2) + 3
            primes.append(p)
            for k in range((2*i*i + 6*i + 3),size,p):
                isPrime[k] = False
    return(primes)

print(fasterPrimesTo(10000))