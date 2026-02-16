# Question 1: Write a python program to verify if the given input string, combinations of characters '{' and '}', is well formed.
s=input('Enter the string')
count = 0
matching = True

for ch in s:
    if ch == '{':
        count += 1
    elif ch == '}':
        count -= 1
    
    if count < 0:
        matching = False
        break

if count == 0 and matching:
    print("Matching")
else:
    print("Not Matching")
