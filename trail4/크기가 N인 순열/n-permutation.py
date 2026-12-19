from itertools import permutations

n = int(input())

arr = [i for i in range(1, n + 1)]

for comb in permutations(arr, n):
    print(*(comb))

