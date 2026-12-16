"""
문제 6. 최대 힙 (MaxHeap)

리스트 하나로 최대 힙을 구현합니다. (교재 3.5) heapq 는 쓰지 않습니다.

    | 메서드    | 하는 일                                         | 사전조건        |
    | --------- | ----------------------------------------------- | --------------- |
    | push(x)   | x 를 넣음                                       | 없음            |
    | pop()     | 가장 큰 값을 꺼내 돌려줌                        | 비어 있지 않음  |
    | peek()    | 가장 큰 값을 돌려줌 (힙은 바뀌지 않음)          | 비어 있지 않음  |
    | len(h)    | 원소의 개수                                     | 없음            |

    - 원소는 self.a 에 담습니다. 0번이 루트이고, i번의 자식은 2i+1, 2i+2, 부모는 (i-1)//2.
    - 사전조건을 어기면 IndexError 를 일으킵니다.
    - push 와 pop 은 O(log n) 이어야 합니다. 정렬하거나 max() 로 찾으면 안 됩니다.

push (위로 올리기)
    맨 끝에 붙이고, 부모보다 크면 부모와 교환하며 올라갑니다.
    루트에 닿거나 부모가 크거나 같으면 멈춥니다.
pop (아래로 내리기)
    루트를 꺼내 두고, 맨 끝 원소를 루트로 옮깁니다. 그다음 두 자식 중 큰 쪽보다
    작으면 그 자식과 교환하며 내려갑니다. 자식이 없거나 자식보다 크거나 같으면 멈춥니다.
    (두 자식이 같으면 왼쪽과 교환합니다.)

예시 (11주차 모의고사 3-(1)과 같습니다)
    h = MaxHeap()
    h.a = [50, 32, 45, 12, 28, 40, 9]     # 이미 최대 힙인 상태에서 시작
    h.push(48)
    h.a      -> [50, 48, 45, 32, 28, 40, 9, 12]
    h.pop()  -> 50
    h.a      -> [48, 32, 45, 12, 28, 40, 9]

    h = MaxHeap()
    for x in [5, 3, 8, 1, 2]: h.push(x)
    [h.pop() for _ in range(5)]   -> [8, 5, 3, 2, 1]

힌트
    - pop 에서 원소가 하나뿐이면 그냥 꺼내고 끝입니다. 맨 끝 원소는 self.a.pop() 으로
      떼어 내면 O(1) 입니다.
    - 내려갈 때 "큰 자식 찾기": 왼쪽 l = 2i+1 이 len 보다 작으면 일단 l, 오른쪽 r 이
      있고 더 크면 r.
"""


class MaxHeap:
    def __init__(self):
        self.a = []

    def push(self, x):
        raise NotImplementedError

    def pop(self):
        raise NotImplementedError

    def peek(self):
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError
