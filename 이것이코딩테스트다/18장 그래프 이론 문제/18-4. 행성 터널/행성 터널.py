def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def union(parent, a, b):
    a = find(parent, a)
    b = find(parent, b)

    if a < b:
        parent[b] = a
    else:
        parent[a] = b


def solution(n, planets):
    answer = 0
    parent = [x for x in range(n)]
    edges = []

    for axis in range(3):
        ordered = sorted(range(n), key=lambda i: planets[i][axis])

        for i in range(n - 1):
            a, b = ordered[i], ordered[i + 1]
            cost = planets[b][axis] - planets[a][axis]
            edges.append((a, b, cost))

    edges.sort(key=lambda x: x[2])

    for a, b, cost in edges:
        if find(parent, a) != find(parent, b):
            union(parent, a, b)
            answer += cost

    return answer
