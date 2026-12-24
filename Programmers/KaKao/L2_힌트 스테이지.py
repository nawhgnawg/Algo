# 2025 카카오 하반기 2차 - 힌트 스테이지
# https://school.programmers.co.kr/learn/courses/30/lessons/468377?language=python3

def solution(cost, hint):
    n = len(cost)
    num_bundles = n - 1
    INF = 10 ** 18

    # mask(0 ~ 2^(n-1) - 1)의 i번째 비트가 1이면 i번 스테이지 번들을 구매한 상태
    # dp[mask] = 해당 번들 조합을 구매했을 때의 최소 비용(번들 가격 + 스테이지 클리어 비용)
    total_masks = 1 << num_bundles
    dp = [INF] * total_masks
    dp[0] = 0

    # 번들 구매 조합(mask)을 오름차순으로 순회하면, 부분집합(prev_mask)이 항상 먼저 계산됨
    for mask in range(total_masks):
        if dp[mask] == INF:
            continue

    # mask에 포함된 번들들로부터 스테이지별 보유 힌트권 개수 집계
    tickets = [0] * n
    bundle_cost = 0
    for b in range(num_bundles):
        if mask & (1 << b):
            bundle_info = hint[b]
            bundle_cost += bundle_info[0]
        for t in bundle_info[1:]:
            idx = t - 1
            if 0 <= idx < n:
                tickets[idx] += 1

    # 각 스테이지에서 사용할 수 있는 최대 힌트권 개수는 n - 1
    stage_cost = 0
    for i in range(n):
        use_cnt = min(tickets[i], n - 1)
        stage_cost += cost[i][use_cnt]

    total_cost = bundle_cost + stage_cost
    if total_cost < dp[mask]:
        dp[mask] = total_cost

    # 아직 안 산 번들 b를 추가로 구매하는 전이
    for b in range(num_bundles):
        if not (mask & (1 << b)):
            next_mask = mask | (1 << b)
            next_bundle_cost = bundle_cost + hint[b][0]

            # 번들 가격만 미리 누적해 하한으로 쓰거나, 다음 mask에서 재계산
            if next_bundle_cost < dp[next_mask]:
                dp[next_mask] = next_bundle_cost

    # 위 전이는 bundle_cost 하한만 넣었으므로, 각 mask별 정확한 비용을 계산해 최솟값 선택
    answer = INF
    for mask in range(total_masks):
        tickets = [0] * n
        bundle_cost = 0
        for b in range(num_bundles):
            if mask & (1 << b):
                bundle_cost += hint[b][0]
                for t in hint[b][1:]:
                    tickets[t - 1] += 1

        stage_cost = sum(cost[i][min(tickets[i], n - 1)] for i in range(n))
        answer = min(answer, bundle_cost + stage_cost)

    return answer