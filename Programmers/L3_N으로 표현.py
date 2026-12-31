# 프로그래머스 - Level 3 - N으로 표현
# https://school.programmers.co.kr/learn/courses/30/lessons/42895?language=python3

def solution(N, number):
    dp = [set() for _ in range(9)]

    for k in range(1, 9):
        # 1. N을 k번 이어 붙인 숫자 추가
        dp[k].add(int(str(N) * k))

        # 2. i + j = k 인 두 집합의 사칙연산 조합
        for i in range(1, k):
            j = k - i
            for a in dp[i]:
                for b in dp[j]:
                    dp[k].add(a + b)
                    dp[k].add(a - b)
                    dp[k].add(a * b)
                    if b != 0:
                        dp[k].add(a // b)
        # 3. 목표 숫자가 만들어지면 즉시 반환
        if number in dp[k]:
            return k

    return -1