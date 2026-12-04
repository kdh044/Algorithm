def solution(n, m, comparisons):
    bits = [1 << i for i in range(n)]
    reach = [0] * n

    for a, b in comparisons:
        reach[a - 1] |= bits[b - 1]

    # 플로이드 워셜
    for k, k_bit in enumerate(bits):
        via_k = reach[k]

        for i in range(n):
            if reach[i] & k_bit:
                reach[i] |= via_k

    # 자신보다 성적이 높은 학생 수
    count = [row.bit_count() for row in reach]

    # 자신보다 성적이 낮은 학생 수 추가
    for row in reach:
        while row:
            bit = row & -row
            count[bit.bit_length() - 1] += 1
            row ^= bit

    # 나머지 모든 학생과 비교 가능한 학생 수
    return sum(total == n - 1 for total in count)
