n = int(input())
numbers = list(map(int, input().split()))

even = sum(1 for x in numbers if x % 2 == 0)
odd = n - even

need_even = True
bundles = 0

while True:
  if need_even:
    if even >= 1:
      even -= 1
      bundles += 1
      need_even = False
    elif odd >= 2:
      odd -= 2
      bundles += 1
      need_even = False
    else:
      break
  else:
    if odd >= 1:
      odd -= 1
      bundles += 1
      need_even = True
    else:
      break

# 남은 홀수가 1개이고 방금 홀수 묶음(need_even == True)을 만든 상태라면
# 남은 홀수를 직전 홀수 묶음에 합쳐 짝수가 되면서 앞의 짝수 묶음과 합쳐짐 -> 1 감소
if odd == 1 and need_even and bundles >= 2:
  bundles -= 1

print(bundles)