T = int(input())
# 여러개의 테스트 케이스가 주어지므로, 각각을 처리합니다.
for test_case in range(1, T + 1):
    N = int(input())
    speed = 0
    distance = 0
    for _ in range(N):
        commands = list(map(int, input().split()))
        if commands[0] == 1:
            speed += commands[1]
        elif commands[0] == 2:
            speed = max(0, speed - commands[1])

        distance += speed

    print(f"#{test_case} {distance}")