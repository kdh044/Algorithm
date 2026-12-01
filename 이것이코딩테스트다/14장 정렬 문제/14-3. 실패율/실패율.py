def solution(N, stages):
    total = len(stages)
    result = []
    
    for i in range(1, N + 1):
        fail = stages.count(i)
        
        if total == 0:
            rate =0
        else:
            rate = fail / total
        total -= fail
        
        result.append((i, rate))
        
        result.sort(key = lambda x: (-x[1],x[0]))
    return [x[0] for x in result]
