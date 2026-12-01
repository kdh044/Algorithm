from bisect import bisect_left, bisect_right

def solution(n, x, numbers):
    left = bisect_left(numbers, x)
    right = bisect_right(numbers, x)
    
    return right - left if right != left else - 1
