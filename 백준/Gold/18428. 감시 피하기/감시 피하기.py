from itertools import combinations

def solution(n, hallway):
    empty = []
    teacher = []
    dx = [1, 0, -1, 0]
    dy = [0, -1, 0, 1]

    for i in range(n):
        for j in range(n):
            if hallway[i][j] == "X":
                empty.append((i, j))
            elif hallway[i][j] == "T":
                teacher.append((i, j))

    for blocks in combinations(empty, 3):
        temp = [row[:] for row in hallway]
        safe = True

        for x, y in blocks:
            temp[x][y] = "O"

        for x, y in teacher:
            for i in range(4):
                nx = x + dx[i]
                ny = y + dy[i]

                while 0 <= nx < n and 0 <= ny < n:
                    if temp[nx][ny] == "O":
                        break

                    if temp[nx][ny] == "S":
                        safe = False
                        break

                    nx += dx[i]
                    ny += dy[i]

        if safe:
            return "YES"

    return "NO"


n = int(input())
hallway = [input().split() for _ in range(n)]

print(solution(n, hallway))