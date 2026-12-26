# 프로그래머스 - Level 2 - 전력망 둘로 나누기
# https://school.programmers.co.kr/learn/courses/30/lessons/86971

# 1. 그래프가 보이면 단방향, 양방향 확인 후 그래프 생성
# 2. 완전 탐색

from collections import deque

def solution(n, wires):
    answer = float('inf')

    # 양방향 그래프
    graph = [[] for _ in range(n + 1)]
    for a, b in wires:
        graph[a].append(b)
        graph[b].append(a)

    # 와이어 하나씩 없애고 그 그룹(a포함)의 전력망 개수를 셈
    for a, b in wires:
        visited = [False] * (n + 1)

        q = deque([a])
        visited[a] = True
        count = 1        # a가 속한 전력망의 송전탑 수

        while q:
            cur = q.popleft()

            for nxt in graph[cur]:
                # 끊기로 한 전선 (a - b, b - a)은 건너뜀
                if (cur == a and nxt == b) or (cur == b or nxt == a):
                    continue

                if not visited[nxt]:
                    visited[nxt] = True
                    q.append(nxt)
                    count += 1

        diff = abs(count - (n - count))
        if diff < answer:
            answer = diff

    return answer

n = 9
wires = [[1, 3], [2, 3], [3, 4], [4, 5], [4, 6], [4, 7], [7, 8], [7, 9]]
print(solution(n, wires))