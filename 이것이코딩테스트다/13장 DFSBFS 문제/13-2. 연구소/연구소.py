from collections import deque
from itertools import combinations

def solution(n, m, board):
    dx = [1,0,-1,0]
    dy = [0,-1,0,1]
    
    empty = []
    viruses = []
    answer = 0
    
    for i in range(n):
        for j in range(m):
            if board[i][j] == 0:
                empty.append((i,j))
            elif board[i][j] == 2:
                viruses.append((i,j))
                
    
    for walls in combinations(empty , 3):
        temp = [row[:] for row in board]
        safe = 0
        
        for x, y in walls:
            temp[x][y] = 1
            
        q = deque(viruses)
        
        while q:
            x,y = q.popleft()

            for i in range(4):
                nx = x + dx[i]
                ny = y + dy[i]
                if 0 <= nx < n and 0 <= ny < m:
                    if temp[nx][ny] == 0:
                        temp[nx][ny] = 2
                        q.append((nx,ny))
            
        for i in range(n):
            for j in range(m):
                if temp[i][j] == 0:
                    safe += 1
        answer = max(answer, safe)
    return answer
