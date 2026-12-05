from collections import deque

def solution(n, m, roads):
    graph = [[] for _ in range(n + 1)]
    distance = [-1] * (n + 1)
    distance[1] = 0
    
    for road in roads:
        graph[road[0]].append(road[1])
        graph[road[1]].append(road[0])
    
    q = deque([1])
    
    while q:
        now = q.popleft()
        for next_node in graph[now]:
            if distance[next_node] == -1:
                distance[next_node] = distance[now] + 1
                q.append(next_node)
    
    max_dist = max(distance)
    node = distance.index(max_dist)
    count = distance.count(max_dist)
    
    return[node,max_dist,count]
