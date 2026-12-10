n = int(input())
blocks = [int(input()) for _ in range(n)]

target = sum(blocks) // n

answer = 0
for i in range(n):
    # 타겟보다 작으면 일단 스킵
    if blocks[i] <= target:
        continue
    
    diff = blocks[i] - target
    answer += diff

print(answer)

