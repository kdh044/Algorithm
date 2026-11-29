from collections import deque

def solution(n, l, r, a):
    dx = [1, 0, -1, 0]
    dy = [0, -1, 0, 1]

    answer = 0

    while True:
        visited = [[False] * n for _ in range(n)]
        moved = False

        for i in range(n):
            for j in range(n):
                if not visited[i][j]:
                    q = deque([(i, j)])
                    visited[i][j] = True
                    union = [(i, j)]

                    while q:
                        x, y = q.popleft()

                        for k in range(4):
                            nx = x + dx[k]
                            ny = y + dy[k]

                            if 0 <= nx < n and 0 <= ny < n:
                                if not visited[nx][ny]:
                                    if l <= abs(a[nx][ny] - a[x][y]) <= r:
                                        visited[nx][ny] = True
                                        q.append((nx, ny))
                                        union.append((nx, ny))

                    if len(union) > 1:
                        moved = True

                    total = 0

                    for x, y in union:
                        total += a[x][y]

                    average = total // len(union)

                    for x, y in union:
                        a[x][y] = average

        if not moved:
            break

        answer += 1

    return answer


n, l, r = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(n)]

print(solution(n, l, r, a))