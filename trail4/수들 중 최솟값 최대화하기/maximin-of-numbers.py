n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

col_used = [False] * n
answer = float("-inf")


def dfs(row, current_min):
    global answer

    if row == n:
      if current_min > answer:
        answer = current_min
      return

    # 가지치기: 이미 현재 최선의 답보다 작거나 같으면 더 볼 필요 없음
    # if current_min <= answer:
    #   return

    # if row == n:
    #   answer = current_min
    #   return

    for col in range(n):
      if not col_used[col]:
        col_used[col] = True
        dfs(row + 1, min(current_min, grid[row][col]))
        col_used[col] = False

dfs(0, float('inf'))

print(answer)
