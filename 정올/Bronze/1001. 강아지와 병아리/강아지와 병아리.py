while True:
    n, legs = map(int, input().split())

    if n == 0 and legs == 0:
        break

    if not (0 <= n <= 1000 and 0 <= legs <= 4000):
        print("INPUT ERROR!")
    elif legs % 2 != 0 or legs < 2*n or legs > 4*n:
        print(0)
    else:
        dog = (legs - 2*n) // 2
        chick = n - dog
        print(dog, chick)