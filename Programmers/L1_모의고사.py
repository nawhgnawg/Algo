# 프로그래머스 고득점 Kit - 완전 탐색 - Level 1 - 모의 고사
# https://school.programmers.co.kr/learn/courses/30/lessons/42840?language=python3

def solution(answers):
    result = []
    n = len(answers)

    no1 = [1, 2, 3, 4, 5]
    no2 = [2, 1, 2, 3, 2, 4, 2, 5]
    no3 = [3, 3, 1, 1, 2, 2, 4, 4, 5, 5]

    # 1번 수포자
    answer_count = 0
    for i in range(n):
        if no1[i % 5] == answers[i]:
            answer_count += 1
    result.append([1, answer_count])

    # 2번 수포자
    answer_count = 0
    for i in range(n):
        if no2[i % 8] == answers[i]:
            answer_count += 1
    result.append([2, answer_count])

    # 3번 수포자
    answer_count = 0
    for i in range(n):
        if no3[i % 10] == answers[i]:
            answer_count += 1
    result.append([3, answer_count])

    result.sort(key=lambda x: (-x[1], x[0]))
    max_score = result[0][1]

    answer = []
    for num, score in result:
        if score == max_score:
            answer.append(num)

    return answer


def ai_solution(answers):
    patterns = [
        [1, 2, 3, 4, 5],
        [2, 1, 2, 3, 2, 4, 2, 5],
        [3, 3, 1, 1, 2, 2, 4, 4, 5, 5],
    ]
    scores = [
        sum(ans == pat[i % len(pat)] for i, ans in enumerate(answers))
        for pat in patterns
    ]
    max_score = max(scores)
    return [i + 1 for i, score in enumerate(scores) if score == max_score]
