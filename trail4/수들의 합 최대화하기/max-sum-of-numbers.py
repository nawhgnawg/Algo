from itertools import combinations

n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]

col_used = [False] * n
ans = -float('inf')

def dfs(row, current_sum):
    global ans
    if row == n:
        if current_sum > ans:
            ans = current_sum
        return

    for col in range(n):
        if not col_used[col]:
            col_used[col] = True
            dfs(row + 1, current_sum + grid[row][col])
            col_used[col] = False
    
dfs(0, 0)
print(ans)
