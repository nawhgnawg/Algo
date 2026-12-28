# 프로그래머스 - Level 2 - 게임 맵 최단거리
# https://school.programmers.co.kr/learn/courses/30/lessons/1844?language=python3

from collections import deque


def solution(maps):
    n = len(maps)
    m = len(maps[0])

    dx, dy = [-1, 1, 0, 0], [0, 0, -1, 1]

    dist = [[0] * m for _ in range(n)]
    dist[0][0] = 1
    q = deque([(0, 0)])

    while q:
        r, c = q.popleft()
        cur_dist = dist[r][c]

        for i in range(4):
            nr = r + dx[i]
            nc = c + dy[i]
            if 0 <= nr < n and 0 <= nc < m and maps[nr][nc] == 1 and dist[nr][nc] == 0:
                if nr == n - 1 and nc == m - 1:
                    return cur_dist + 1
                dist[nr][nc] = cur_dist + 1
                q.append((nr, nc))

    return -1

#     n = len(maps)
#     m = len(maps[0])

#     visited = [[False] * m for _ in range(n)]

#     q = deque()
#     q.append((0, 0))

#     dx = [-1, 1, 0, 0]
#     dy = [0, 0, -1, 1]

#     visited[0][0] = True
#     while q:
#         y, x = q.popleft()
#         for i in range(4):
#             nx = x + dx[i]
#             ny = y + dy[i]
#             if 0 <= nx < m and 0 <= ny < n and maps[ny][nx] == 1:
#                 if not visited[ny][nx]:
#                     visited[ny][nx] = True
#                     q.append((ny, nx))
#                     maps[ny][nx] = maps[y][x] + 1
#     if maps[n - 1][m - 1] == 1:
#         return -1
#     else:
#         return maps[n - 1][m - 1]
