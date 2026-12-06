from itertools import permutations
import sys

input = sys.stdin.readline

n = int(input())
rounds = [tuple(map(int, input().split())) for _ in range(n)]

# beats[x] == y 이면 x가 y를 이긴다 (0: 가위, 1: 바위, 2: 보)
beats = {0: 2, 1: 0, 2: 1}

max_wins = 0

# 숫자 1, 2, 3에 각각 (0, 1, 2) 중 하나를 매핑하는 6가지 경우
for mapping in permutations((0, 1, 2)):
  # num_to_hand[1], num_to_hand[2], num_to_hand[3]
  num_to_hand = {1: mapping[0], 2: mapping[1], 3: mapping[2]}

  wins = 0
  for a, b in rounds:
    hand_a = num_to_hand[a]
    hand_b = num_to_hand[b]
    if beats[hand_a] == hand_b:
      wins += 1

  if wins > max_wins:
    max_wins = wins

print(max_wins)