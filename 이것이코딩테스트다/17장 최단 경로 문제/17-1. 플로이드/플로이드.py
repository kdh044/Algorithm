import math
def solution(n, m, buses):
    graph = [[math.inf] * (n + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        graph[i][i] = 0
        
    for a, b, c in buses:
        graph[a][b] = min(graph[a][b],c)
        
    for k in range(1, n + 1):
        for a in range(1, n + 1):
            for b in range(1, n + 1):
                graph[a][b] = min(
                graph[a][b],
                graph[a][k] + graph[k][b]
                )
    
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            if graph[a][b] == math.inf:
                graph[a][b] = 0
                
    return [row[1:] for row in graph[1:]]
