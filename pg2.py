# Write a program to find the length of longest sub string of a given string which contains exactly k unique characters.
# Example 1: s = aabbcc
# K = 2
# Output = 4

# Example 2: aabacbebebe
# K = 3
# Output = 7
s = input("Enter the string: ")
k = int(input("Enter k: "))
max_len = 0

for i in range(len(s)):
    unique = set()
    for j in range(i, len(s)):
        unique.add(s[j])

        if len(unique) == k:
            max_len = max(max_len, j - i + 1)
        elif len(unique) > k:
            break

print("Output =", max_len)
