import sys
input = sys.stdin.readline

def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

def union(parent, a, b):
    a = find(parent, a)
    b = find(parent, b)

    if a > b:
        parent[b] = a
    else:
        parent[a] = b

n = int(input())
planets = [list(map(int, input().split())) for _ in range(n)]

answer = 0
parent = [x for x in range(n)]
edges = []

for axis in range(3):
    ordered = [i for i in range(n)]
    ordered.sort(key=lambda i: planets[i][axis])

    for i in range(n - 1):
        a = ordered[i]
        b = ordered[i + 1]

        dx = abs(planets[b][0] - planets[a][0])
        dy = abs(planets[b][1] - planets[a][1])
        dz = abs(planets[b][2] - planets[a][2])

        cost = min(dx, dy, dz)
        edges.append((a, b, cost))

edges.sort(key=lambda x: x[2])

for a, b, cost in edges:
    if find(parent, a) != find(parent, b):
        union(parent, a, b)
        answer += cost

print(answer)