n = int(input())
arr = list(input().split())

# 목표 순서대로 앞에서부터 채워 나가는 방식
target = sorted(arr)

swap = 0
for i in range(n):
    if arr[i] != target[i]:
        # i 이후에서 target[i]와 같은 가장 가까운 문자를 찾아 i 위치로 끌어옴
        for j in range(i + 1, n):
            if arr[j] == target[i]:
                # 인접 스왑으로 j -> i 이동
                for k in range(j, i, -1):
                    arr[k], arr[k - 1] = arr[k - 1], arr[k]
                    swap += 1
                break

print(swap)