def solution(n, soldiers):
    dp = [1] * n

    for i in range(n):
        for j in range(i):
            if soldiers[j] > soldiers[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    return n - max(dp)


n = int(input())
soldiers = list(map(int, input().split()))

print(solution(n, soldiers))