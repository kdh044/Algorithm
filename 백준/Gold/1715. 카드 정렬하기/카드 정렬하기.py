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


n = int(input())
cards = [int(input()) for _ in range(n)]

print(solution(n, cards))