from bisect import bisect_left, bisect_right

def solution(words, queries):
    answer = []
    
    arr = [[] for _ in range(10001)]
    reserved_arr = [[] for _ in range(10001)]
    
    for word in words:
        arr[len(word)].append(word)
        reserved_arr[len(word)].append(word[::-1])
        
    for i in range(10001):
        arr[i].sort()
        reserved_arr[i].sort()
        
    for query in queries:
        if query[0] == "?":
            target = reserved_arr[len(query)]
            query = query[::-1]
        else:
            target = arr[len(query)]
            
        left = query.replace("?", "a")
        right = query.replace("?", "z")

        count = bisect_right(target, right) - bisect_left(target, left)
        answer.append(count)

    return answer
