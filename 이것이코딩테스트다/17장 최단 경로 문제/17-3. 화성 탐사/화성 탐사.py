import heapq
import math

def solution(cases):
    answer = []
    
    dx = [1,0,-1,0]
    dy = [0,-1,0,1]
    for graph in cases:
        n = len(graph)
        distance = [[math.inf] * (n + 1) for _ in range(n + 1)]
        
        q = []
        distance[0][0] = graph[0][0]
        heapq.heappush(q, (graph[0][0] ,0 ,0))
        
        while q:
            cost,x,y = heapq.heappop(q)
            
            for i in range(4):
                nx = x + dx[i]
                ny = y + dy[i]
                
                if 0 <= nx < n and 0 <= ny < n:
                    new_cost = cost + graph[nx][ny]
                    if new_cost < distance[nx][ny]:
                        distance[nx][ny] = new_cost
                        heapq.heappush(q,(new_cost,nx,ny))
                        
        answer.append(distance[n-1][n-1])
            
    return answer
