"""
문제 1. 스택 만들기와 진법 변환 (Stack, to_base)

교재 1장의 스택 ADT 명세를 그대로 class 로 구현하고, 그 스택으로 진법 변환을 합니다.

(1) class Stack
    | 연산        | 하는 일                                     | 사전조건        |
    | ----------- | ------------------------------------------- | --------------- |
    | push(e)     | e 를 맨 위에 추가                           | 없음            |
    | pop()       | 맨 위 원소를 제거하고 돌려줌                | 비어 있지 않음  |
    | top()       | 맨 위 원소를 돌려줌 (스택은 바뀌지 않음)    | 비어 있지 않음  |
    | is_empty()  | 비었으면 True                               | 없음            |
    | len(s)      | 원소의 개수 (__len__ 을 만들면 len() 이 됨) | 없음            |

    - 사전조건을 어기면(빈 스택에서 pop, top) IndexError 를 일으킵니다.
      raise IndexError("빈 스택") 처럼 씁니다.
    - 원소는 파이썬 리스트 하나에 담고, 리스트의 "끝"을 맨 위로 씁니다.
      그래야 push, pop 이 모두 O(1) 입니다. (리스트 앞에서 넣고 빼면 O(n))

(2) to_base(n, b)
    0 이상의 정수 n 을 b 진법(2 ≤ b ≤ 16)으로 나타낸 문자열을 돌려줍니다.
    10 ~ 15 는 "A" ~ "F" 로 씁니다. 반드시 위에서 만든 Stack 을 씁니다.
    bin(), hex(), format() 같은 내장 변환은 쓰지 않습니다.

예시
    s = Stack()
    s.push("x"); s.push("y"); s.push("z")
    s.top()        -> "z"
    s.pop()        -> "z"
    len(s)         -> 2
    s.is_empty()   -> False
    Stack().pop()  -> IndexError

    to_base(13, 2)     -> "1101"
    to_base(255, 16)   -> "FF"
    to_base(100, 8)    -> "144"
    to_base(0, 2)      -> "0"

생각하는 법
    n 을 b 로 계속 나누면 나머지가 "낮은 자리부터" 나옵니다. 그런데 글자는
    "높은 자리부터" 써야 하므로, 나온 순서를 뒤집어야 합니다.
    나머지를 차례로 push 하고, 다 나눈 뒤 pop 하면서 이어 붙이면 저절로 뒤집힙니다.
    이것이 후입선출(LIFO) 의 쓰임입니다.

        13 ÷ 2 = 6 … 1   push 1
         6 ÷ 2 = 3 … 0   push 0
         3 ÷ 2 = 1 … 1   push 1
         1 ÷ 2 = 0 … 1   push 1      스택(아래→위) : 1 0 1 1
        pop 하며 이어 붙이기 -> "1101"

힌트
    - 자리 글자는 digits = "0123456789ABCDEF" 에서 digits[나머지] 로 꺼냅니다.
    - n 이 0 이면 나눗셈을 한 번도 안 하게 되니 따로 처리합니다.
    - is_empty() 는 len(self.items) == 0 한 줄이면 됩니다.
"""


class Stack:
    def __init__(self):
        self.items = []

    def push(self, e):
        raise NotImplementedError

    def pop(self):
        raise NotImplementedError

    def top(self):
        raise NotImplementedError

    def is_empty(self) -> bool:
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError


def to_base(n: int, b: int) -> str:
    raise NotImplementedError
