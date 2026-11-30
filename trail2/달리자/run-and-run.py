n = int(input())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

diff_a = 0  # 지금까지 등장한 총 인원 (A 누적합)
diff_b = 0  # 지금까지 자리 잡은 총 인원 (B 누적합)
total_distance = 0

for i in range(n):
    diff_a += a[i]
    diff_b += b[i]
    # i번 집까지 처리한 뒤 오른쪽으로 넘어가며 1칸 더 이동해야 하는 인원 수
    total_distance += diff_a - diff_b

print(total_distance)