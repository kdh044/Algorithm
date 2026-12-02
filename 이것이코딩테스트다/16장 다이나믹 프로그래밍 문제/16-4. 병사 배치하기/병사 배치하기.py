def solution(n, soldiers):
    dp = [1] * (n + 1)
    
    for i in range(1,n):
        for j in range(i):
            if soldiers[j] > soldiers[i]:
                dp[i] = max(dp[i], dp[j] + 1)
                
    return n - max(dp)
