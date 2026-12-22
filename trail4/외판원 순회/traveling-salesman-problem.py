import sys

input = sys.stdin.readline

INF = 10**9

n = int(input().strip())
A = [list(map(int, input().split())) for _ in range(n)]

# 0번부터 n-1번까지의 모든 지점을 방문했을 때의 비트마스크 값을 미리 계산합니다.
full_mask = (1 << n) - 1
dp = [[-1] * n for _ in range(1 << n)]


def dfs(mask, curr):
  if mask == full_mask:
    # 0으로 돌아갈 수 있는 경우만 유효 (이동 불가 비용을 0으로 두는 문제 기준)
    return A[curr][0] if A[curr][0] > 0 else INF

  if dp[mask][curr] != -1:
    return dp[mask][curr]

  best = INF
  for nxt in range(n):
    if not (mask & (1 << nxt)) and A[curr][nxt] > 0:
      cost = A[curr][nxt] + dfs(mask | (1 << nxt), nxt)
      if cost < best:
        best = cost

  dp[mask][curr] = best
  return best


ans = dfs(1, 0)  # 0번(1번 지점) 방문 상태로 시작
print(-1 if ans >= INF else ans)