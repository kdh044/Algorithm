a = list(map(int, input().split()))

odd = 0
even = 0

for x in a:
    if x % 2 == 0:
        even = max(even, x)
    else:
        odd = max(odd, x)

print(odd + even)