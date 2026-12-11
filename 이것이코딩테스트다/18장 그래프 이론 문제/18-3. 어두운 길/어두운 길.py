def solution(n, m, roads):
    answer = 0
    
    roads.sort(key=lambda x: x[2])
    parent = [x for x in range(n)]

    for x, y,  z in roads:
        if find(parent,x) != find(parent,y):
            union(parent,x,y)
        else:
            answer += z
            
    return answer

def find(parent, x):
    while parent[x] != x:
        x = parent[x]
    return x

def union(parent,a ,b):
    a = find(parent, a)
    b = find(parent, b)
    
    if a < b:
        parent[b] = a
    else:
        parent[a] = b
