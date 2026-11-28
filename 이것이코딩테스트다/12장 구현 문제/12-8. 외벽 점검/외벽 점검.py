from itertools import permutations
import math

def solution(n, weak, dist):
    length = len(weak)
    answer = math.inf
    
    for i in range(length):
        weak.append(weak[i] + n)
    
    for start in range(length):
        for friends in permutations(dist):
            count = 1
            position = weak[start] + friends[0]
            
            for i in range(start, start + length):
                if weak[i] > position:
                    count += 1
                    
                    if count > len(dist):
                        break
                    
                    position = weak[i] + friends[count - 1]
            answer = min(answer, count)
                    
    if answer > len(dist):
        return -1
                    
    return answer
