def solution(n, numbers):
    left = 0
    right = n - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if numbers[mid] > mid:
            right = mid - 1
            mid = (left + right) // 2
        elif numbers[mid] < mid:
            left = mid + 1
            mid = (left + right) // 2
        else:
            return mid
        
    return -1
