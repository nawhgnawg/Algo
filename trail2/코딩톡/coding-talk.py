import sys

n, m, p = map(int, input().split())
messages = []
for _ in range(m):
    sender, unread = input().split()
    messages.append((sender, int(unread)))

target_unread = messages[p - 1][1]

if target_unread == 0:
    print()
    sys.exit()

# 기본적으로 모든 인원이 읽지 않았을 가능성 후보
possible_unread = {chr(ord('A') + i) for i in range(n)}

# 동일한 안 읽은 인원 수를 기록한 메시지에서 메시지를 보낸 사람은
# 해당 시점에 대화방을 읽고 있었으므로 후보에서 제외
for s, u in messages:
    if u >= target_unread:
        possible_unread.discard(s)

print(" ".join(sorted(possible_unread)))