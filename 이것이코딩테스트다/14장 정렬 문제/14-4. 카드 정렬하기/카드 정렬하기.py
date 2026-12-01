import heapq
def solution(n, cards):
    heapq.heapify(cards)
    answer = 0
    
    while len(cards) > 1:
        a = heapq.heappop(cards)
        b = heapq.heappop(cards)
        
        c = a + b
        
        answer += c
        heapq.heappush(cards, c)
    
    
    return answer
