N = int(input())
info = [tuple(map(int, input().split())) for _ in range(N)]

# 처음 관측된 비둘기면 count에 넣고, 이미 있었으면 값을 비교해서 바뀌었는지 확인
answer = 0
count = {}
for p, x in info:
    if p not in count.keys():
        count[p] = x
    else:
        if count[p] != x:
            count[p] = x
            answer += 1
        
print(answer)

