# 프로그래머스 - Level 2 - 소수 찾기
# https://school.programmers.co.kr/learn/courses/30/lessons/42839?language=python3

from itertools import permutations

def solution(numbers):
    candidates = set()

    # 1. 길이 1 ~ len(numbers)의 모든 순열로 정수 생성(선행 0 자동 제거)
    for length in range(1, len(numbers) + 1):
        for perm in permutations(numbers, length):
            candidates.add(int("".join(perm)))

    max_num = max(candidates)
    if max_num < 2:
        return 0

    # 2. 에라토스테네스의 체
    is_prime = [True] * (max_num + 1)
    is_prime[0] = is_prime[1] = False

    for i in range(2, int(max_num ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, max_num + 1, i):
                is_prime[j] = False

    # 3. 후보 중 소수 개수 카운트
    return sum(1 for num in candidates if is_prime[num])