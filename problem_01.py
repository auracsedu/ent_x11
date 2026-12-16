"""
문제 1. 스택 만들기와 괄호 검사 (Stack, is_balanced)

교재 1장의 스택 ADT 명세를 그대로 class 로 구현하고, 그 스택으로 괄호 검사를 합니다.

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

(2) is_balanced(s)
    문자열 s 의 괄호 ( ) [ ] { } 가 짝이 맞으면 True, 아니면 False 를 돌려줍니다.
    괄호가 아닌 문자는 무시합니다. 반드시 위에서 만든 Stack 을 씁니다.

예시
    s = Stack()
    s.push(1); s.push(2); s.push(3)
    s.top()        -> 3
    s.pop()        -> 3
    len(s)         -> 2
    s.is_empty()   -> False
    Stack().pop()  -> IndexError

    is_balanced("{[()]}")        -> True
    is_balanced("([)]")          -> False   # ) 를 읽을 때 맨 위가 [ 라서
    is_balanced("(()")           -> False   # 다 읽어도 ( 가 남아서
    is_balanced("())")           -> False   # ) 를 읽을 때 스택이 비어 있어서
    is_balanced("print(a[0])")   -> True    # 괄호가 아닌 문자는 무시

생각하는 법
    여는 괄호는 push, 닫는 괄호를 만나면 pop 해서 짝이 맞는지 봅니다.
    "가장 나중에 연 괄호가 가장 먼저 닫혀야 한다" 가 바로 후입선출(LIFO) 입니다.
    틀리는 경우는 세 가지뿐입니다.
        ① 닫는 괄호인데 스택이 비었다   ② 꺼낸 것이 짝이 아니다   ③ 다 읽었는데 남았다

힌트
    - 짝은 딕셔너리로 적어 두면 편합니다: pairs = {")": "(", "]": "[", "}": "{"}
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


def is_balanced(s: str) -> bool:
    raise NotImplementedError
