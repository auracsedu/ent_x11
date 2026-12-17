"""
문제 5. 라운드 로빈 스케줄링 (round_robin)

9주차에 배운 라운드 로빈(RR)을 큐로 흉내 냅니다.
작업 목록 jobs 는 (이름, 필요한 시간) 튜플의 리스트이고, 모두 시각 0에 이 순서로
대기열에 들어와 있습니다. 한 번에 최대 quantum 만큼만 실행하고, 다 못 끝낸 작업은
대기열의 맨 뒤로 다시 들어갑니다.

각 작업이 "끝난 순서대로" (이름, 끝난 시각) 을 담은 리스트를 돌려주는 함수
round_robin(jobs, quantum)을 작성하세요.

    - 작업을 바꾸는 데 드는 시간은 없다고 봅니다.
    - 필요한 시간과 quantum 은 1 이상의 정수입니다.
    - jobs 는 바꾸지 않습니다.
    - 큐는 collections.deque 를 씁니다. (append 로 넣고 popleft 로 꺼냄)
      리스트의 pop(0) 은 O(n) 이라 쓰지 않습니다. 테스트가 확인합니다.

예시
    round_robin([("A", 5), ("B", 2), ("C", 4)], 2)
        -> [("B", 4), ("C", 10), ("A", 11)]

        시각  0~2  A 실행 (남은 3)  -> A 를 맨 뒤로      대기열: B C A
        시각  2~4  B 실행 (남은 0)  -> B 끝, 시각 4       대기열: C A
        시각  4~6  C 실행 (남은 2)  -> C 를 맨 뒤로      대기열: A C
        시각  6~8  A 실행 (남은 1)                        대기열: C A
        시각 8~10  C 실행 (남은 0)  -> C 끝, 시각 10      대기열: A
        시각 10~11 A 실행 (남은 0)  -> A 끝, 시각 11 (quantum 보다 적게 남으면 남은 만큼만)

    round_robin([("A", 5), ("B", 2), ("C", 4)], 10)
        -> [("A", 5), ("B", 7), ("C", 11)]         # quantum 이 크면 FCFS 와 같아짐
    round_robin([], 3)   -> []

힌트
    - 대기열에는 [이름, 남은 시간] 을 넣어 두고, 꺼낼 때마다 min(남은 시간, quantum) 만큼
      실행합니다. 지금 시각을 변수 하나로 들고 다닙니다.
    - from collections import deque
"""


def round_robin(jobs: list, quantum: int) -> list:
    raise NotImplementedError
