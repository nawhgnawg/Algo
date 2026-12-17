import ssl

n = int(input())
segments = [tuple(map(int, input().split())) for _ in range(n)]

min_dist = float('inf')
for i in range(n):
    max_x = 0
    min_x = float('inf')
    for j in range(n):
        if i == j:
            continue

        s, e = segments[j]
        if s < min_x:
            min_x = s

        if e > max_x:
            max_x = e
        
    current_dist = max_x - min_x
    if current_dist < min_dist:
        min_dist = current_dist

print(min_dist)
        
