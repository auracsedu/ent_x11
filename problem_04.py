"""
문제 4. 큐 활용: 중요도 프린터 (print_order, when_printed)

큐는 "먼저 온 것을 먼저 처리한다" 가 필요할 때 씁니다. (교재 2.2)
이 문제에서는 collections.deque 를 큐로 씁니다. append 가 enqueue,
popleft() 가 dequeue 입니다. (리스트의 pop(0) 은 O(n) 이라 쓰지 않습니다.)

사무실 프린터에 문서들이 순서대로 줄을 서 있습니다. priorities[i] 는 i 번 문서의
중요도(클수록 중요)입니다. 프린터는 다음 규칙을 반복합니다.

    ① 큐 맨 앞의 문서를 꺼냅니다.
    ② 큐에 남은 문서 중 꺼낸 문서보다 중요도가 높은 것이 하나라도 있으면,
       꺼낸 문서를 인쇄하지 않고 큐의 맨 뒤에 다시 넣습니다.
    ③ 그렇지 않으면 꺼낸 문서를 인쇄합니다.

(1) print_order(priorities)
    문서 번호(0부터)를 인쇄되는 순서대로 담은 리스트를 돌려줍니다.

(2) when_printed(priorities, target)
    target 번 문서가 몇 번째로 인쇄되는지(1부터 셈) 돌려줍니다.
    print_order 를 불러서 써도 됩니다.

예시
    print_order([2, 1, 3, 2])           -> [2, 3, 0, 1]
    when_printed([2, 1, 3, 2], 2)       -> 1
    when_printed([2, 1, 3, 2], 0)       -> 3

    print_order([1, 1, 9, 1, 1, 1])     -> [2, 3, 4, 5, 0, 1]
    when_printed([1, 1, 9, 1, 1, 1], 0) -> 5

    [2, 1, 3, 2] 를 따라가 보면 (큐의 원소는 (중요도, 번호))
        큐 : (2,0) (1,1) (3,2) (2,3)
        (2,0) 꺼냄, 3 이 남아 있음 -> 뒤로      큐 : (1,1) (3,2) (2,3) (2,0)
        (1,1) 꺼냄, 더 높은 것 있음 -> 뒤로     큐 : (3,2) (2,3) (2,0) (1,1)
        (3,2) 꺼냄, 더 높은 것 없음 -> 인쇄     인쇄 : [2]
        (2,3) 꺼냄, 남은 2, 1 보다 낮지 않음 -> 인쇄    인쇄 : [2, 3]
        (2,0) 인쇄, (1,1) 인쇄                 인쇄 : [2, 3, 0, 1]

생각하는 법
    - 번호를 잃어버리지 않도록 큐에는 (중요도, 번호) 짝을 넣습니다.
    - "남은 것 중 더 높은 것이 있나?" 는 any(p > cur for p, _ in q) 처럼 확인합니다.
      이 문제는 문서가 많지 않아서(1000개 이하) 매번 훑어도 됩니다.
    - 중요도가 같은 문서끼리는 원래 순서가 유지됩니다. 왜 그런지 생각해 보세요.
"""
from collections import deque


def print_order(priorities: list) -> list:
    raise NotImplementedError


def when_printed(priorities: list, target: int) -> int:
    raise NotImplementedError
