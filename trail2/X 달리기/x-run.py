X = int(input())

dist = 1  # 1초에 속력 1로 1만큼 이동한 상태부터 시작
speed = 1
time = 1

def min_decel_dist(v: int) -> int:
  # 현재 속력 v에서 1까지 1씩 줄이며 멈추는 데 필요한 최소 거리: 1 + 2 + ... + (v - 1)
  if v <= 1:
    return 0
  return (v - 1) * v // 2

while dist < X:
  time += 1
  rem = X - dist

  # 다음 후보 우선순위: 가속(speed + 1) -> 유지(speed) -> 감속(speed - 1)
  # 단, 이동한 뒤에도 남은 거리가 (다음 속력 -> 1) 감속 거리를 감당할 수 있어야 함
  chosen = None
  for cand in (speed + 1, speed, speed - 1):
    if cand < 1:
      continue
    if rem - cand >= min_decel_dist(cand):
      chosen = cand
      break

  speed = chosen
  dist += speed

print(time)



