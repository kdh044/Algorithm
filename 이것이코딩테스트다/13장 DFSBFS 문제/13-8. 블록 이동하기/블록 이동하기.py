from collections import deque

def solution(board):
    n = len(board)
    
    new_board = [[1] * (n + 2) for i in range(n+2)]
    for i in range(n):
        for j in range(n):
            new_board[i + 1][j + 1] = board[i][j]
            
    dx = [1,0,-1,0]
    dy = [0,-1,0,1]
    
    q = deque([((1,1), (1,2) , 0)])
    
    visited = set()
    visited.add(((1,1),(1,2)))
    
    while q:
        pos1, pos2, time = q.popleft()
        
        x1 , y1 = pos1
        x2 , y2 = pos2
        
        if pos1 == (n, n) or pos2 == (n,n):
            return time
        
        for k in range(4):
            nx1 = x1 + dx[k]
            ny1 = y1 + dy[k]
            
            nx2 = x2 + dx[k]
            ny2 = y2 + dy[k]
            
            if new_board[nx1][ny1] == 0 and new_board[nx2][ny2] == 0:
                next_pos = ((nx1, ny1), (nx2, ny2))
                
                if next_pos not in visited:
                    visited.add(next_pos)
                    q.append((next_pos[0],next_pos[1], time + 1))

        if x1 == x2:
            for d in [-1,1]:
                if new_board[x1+d][y1] == 0 and new_board[x2+d][y2] == 0:
                    
                    next_pos1 = ((x1,y1), (x1+d ,y1))
                    next_pos2 = ((x2,y2), (x2+d, y2))  
                    
                    for next_pos in [next_pos1,next_pos2]:
                        next_pos = tuple(sorted(next_pos))
                        
                        if next_pos not in visited:
                            visited.add(next_pos)
                            q.append((next_pos[0],next_pos[1], time +1))
        elif y1 == y2:
            for d in [-1,1]:
                    if new_board[x1][y1+d] == 0 and new_board[x2][y2+d] == 0:

                        next_pos1 = ((x1,y1), (x1, y2+d))
                        next_pos2 = ((x2,y2), (x2, y1+d))  

                        for next_pos in [next_pos1,next_pos2]:
                            next_pos = tuple(sorted(next_pos))

                            if next_pos not in visited:
                                visited.add(next_pos)
                                q.append((next_pos[0],next_pos[1], time +1))
