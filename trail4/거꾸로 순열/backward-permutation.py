from itertools import permutations

n = int(input())

arr = [i for i in range(1, n + 1)]

answer = []
for per in permutations(arr, n):
    answer.append(per)

answer.sort(reverse=True)

for per in answer:
    print(*per)