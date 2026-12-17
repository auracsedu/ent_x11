"""
문제 3. 원형 큐 (CircularQueue)

크기가 정해진 리스트 하나로 큐 ADT 를 구현합니다. (교재 2.2)

    | 연산        | 하는 일                                   | 사전조건        |
    | ----------- | ----------------------------------------- | --------------- |
    | enqueue(e)  | e 를 맨 뒤에 추가                         | 가득 차지 않음  |
    | dequeue()   | 맨 앞 원소를 제거하고 돌려줌              | 비어 있지 않음  |
    | front()     | 맨 앞 원소를 돌려줌 (큐는 바뀌지 않음)    | 비어 있지 않음  |
    | is_empty()  | 비었으면 True                             | 없음            |
    | is_full()   | 가득 찼으면 True                          | 없음            |
    | len(q)      | 원소의 개수                               | 없음            |

    - 사전조건을 어기면 IndexError 를 일으킵니다.
    - __init__ 은 이미 써 두었습니다. 이 세 변수만으로 구현합니다.
        self.a     길이가 capacity 로 고정된 리스트. 빈칸은 None
        self.head  맨 앞 원소가 있는 칸의 번호
        self.size  들어 있는 원소의 개수
    - self.a 의 길이는 절대 바뀌지 않아야 합니다. append, pop, insert, del 을
      self.a 에 쓰지 않습니다. (테스트가 확인합니다)
    - dequeue 한 칸은 None 으로 비웁니다.

예시 (11주차 모의고사 1-(3)과 같습니다)
    q = CircularQueue(5)
    for x in [1, 2, 3, 4]: q.enqueue(x)
    q.a                 -> [1, 2, 3, 4, None]
    q.dequeue(), q.dequeue(), q.dequeue()   -> 1, 2, 3
    q.a                 -> [None, None, None, 4, None]      head = 3, size = 1
    for x in [5, 6, 7]: q.enqueue(x)
    q.a                 -> [6, 7, None, 4, 5]               head = 3, size = 4
    q.front()           -> 4
    q.enqueue(8); q.is_full()   -> True
    q.enqueue(9)        -> IndexError

생각하는 법
    맨 뒤 다음 빈칸은 (head + size) % capacity 번 칸입니다.
    꺼낸 뒤 head 는 (head + 1) % capacity 로 한 칸 나아갑니다.
    끝 칸 다음은 다시 0번 칸이라서 "원형" 입니다. 앞에서 빼도 아무것도 밀지 않으므로
    enqueue, dequeue 가 모두 O(1) 입니다.
"""


class CircularQueue:
    def __init__(self, capacity: int):
        self.a = [None] * capacity
        self.head = 0
        self.size = 0

    def enqueue(self, e):
        raise NotImplementedError

    def dequeue(self):
        raise NotImplementedError

    def front(self):
        raise NotImplementedError

    def is_empty(self) -> bool:
        raise NotImplementedError

    def is_full(self) -> bool:
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError
