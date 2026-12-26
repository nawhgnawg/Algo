# 프로그래머스 - Level 2 - 소수 찾기
# https://school.programmers.co.kr/learn/courses/30/lessons/42839?language=python3

from itertools import permutations

# 1. 순열로 모든 정수 생성
# 2. max_num을 구해서 max_num까지의 배열 생성
# 3. 에라토스테네스의 체를 사용해 소수 판별
# 3.1 에라토스테네스의 체는 소수가 아닌 수를 배수 단위로 한꺼번에 지워나가는 소수 판별법이다.
# 3.2 에라토스테네스의 체는 숫자 2부터 시작해 "어떤 수 i가 소수라면, i의 배수들은 소수가 아니다"라는 성질을 이용한다.
#  예) 1. 처음엔 0과 1은 소수가 아니므로 False, 나머지는 True로 둡니다.
#      2. i = 2 (소수): 4, 6, 8, 10, 12, 14...을 전부 False로 지운다.
#      3. i = 3 (소수): 9, 12, 15, 18...을 전부 False로 지운다.
#      4. i = 4는 이미 지워졌으므로 건너뛴다.
#      5. i = 5 (소수): 25, 30...을 전부 False로 지운다.
# 3.3 왜 int(max_num ** 0.5) + 1까지만 돌까?
#  -> 30 같은 합성수 a x b는 적어도 하나가 루트 30(5.47) 이하입니다. 5까지만 배수를 지워도 그보다 큰 수들의 배수는 이미 앞 단계에서 다 지워졌기 때문입니다.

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


def solution2(numbers):

    def is_prime(num: int) -> bool:
        # 2보다 작으면 소수 아님
        if num < 2:
            return False
        if num == 2:
            return True
        if num % 2 == 0:
            return False

        # 3부터 sqrt(num)까지 홀수만 나누어 떨어지는지 확인
        i = 3
        while i * i <= num:
            if num % i == 0:
                return False
            i += 2

        return True

    candidates = set()
    for length in range(1, len(numbers) + 1):
        for perm in permutations(numbers, length):
            candidates.add(int("".join(perm)))

    answer = 0
    for num in candidates:
        if is_prime(num):
            answer += 1

    return answer

numbers = "17"
print(solution2(numbers))