from collections import deque

def solution(n, m, connections, plan):
    visited = [False] * (n + 1)
    q = deque([plan[0]])
    
    visited[plan[0]] = True
    
    while q:
        x = q.popleft()
        
        for i in range(n):
            if connections[x - 1][i] == 1:
                if not visited[i + 1]:
                    visited[i + 1] = True
                    q.append(i + 1)
   
    for city in plan:
        if not visited[city]:
            return "NO"
    return "YES"
