a = list(map(int, input().split()))

odd = [x for x in a if x % 2 == 1]
even = [x for x in a if x % 2 == 0]

answer = max(odd, default=0) + max(even, default=0)

print(answer)