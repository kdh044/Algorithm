def solution(g, p, gates):
    parent = [i for i in range(g + 1)]
    answer = 0
    
    for gate in gates:
        x = find(parent,gate)
        
        if x == 0:
            break
        
        parent[x] = find(parent, x - 1)
        answer += 1
    return answer
    
def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x
