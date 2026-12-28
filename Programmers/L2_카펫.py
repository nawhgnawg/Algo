# 프로그래머스 - Level 2 - 카펫
# https://school.programmers.co.kr/learn/courses/30/lessons/42842?language=python3


def solution(brown, yellow):
    # width = y_w + 2
    # height = y_h + 2
    # 문제 조건상 width >= height이므로 y_w >= y_h

    for y_h in range(1, int(yellow ** 0.5) + 1):
        if yellow % y_h != 0:
            continue

        y_w = yellow // y_h
        width = y_w + 2
        height = y_h + 2

        if (width * height - yellow) == brown:
            return [width, height]

    return []

#     answer = []
#     total = brown + yellow  # a * b = total
#     for b in range(1, total + 1):
#         if (total / b) % 1 == 0:  # total / b = a
#             a = total / b
#             if a >= b:  # a >= b
#                 if 2 * a + 2 * b == brown + 4:  # 2*a + 2*b = brown + 4
#                     return [a, b]

#     return answer