"""
문제 9. 힙 정렬 (sift_down, heapify, heap_sort)

문제 8의 "아래로 내리기" 를 그대로 써서, 리스트 a 를 제자리(in place)에서
오름차순으로 정렬합니다. 새 리스트를 만들지 않고 a 안에서 자리만 바꿉니다.
(교재 3.5 힙, 「알고리즘」 정렬)

(1) sift_down(a, i, n)
    a 의 앞쪽 n 칸(a[0] ~ a[n-1])만 최대 힙으로 봅니다. i 번 원소를 아래로 내립니다.
    - i 의 자식은 2i+1, 2i+2 이고, n 보다 작은 번호만 자식으로 칩니다.
    - 두 자식 중 큰 쪽보다 작으면 그 자식과 교환하고, 그 자리에서 계속합니다.
      (두 자식이 같으면 왼쪽과 교환합니다.)
    - 돌려주는 값은 없습니다(None).

(2) heapify(a)
    a 전체를 최대 힙으로 바꿉니다.
    자식이 있는 마지막 노드(n//2 - 1 번)부터 0 번까지 거꾸로 sift_down 합니다.
    이렇게 하면 O(n) 입니다. (하나씩 push 하면 O(n log n))

(3) heap_sort(a)
    heapify 한 뒤 다음을 반복합니다.
        맨 앞(가장 큰 값)과 힙의 마지막 칸을 바꾼다 -> 그 칸은 자리가 정해짐
        힙 크기를 1 줄이고, 0 번을 sift_down 한다
    a 자체가 정렬되고, 돌려주는 값은 없습니다(None). list.sort() 와 같은 방식입니다.

    - sorted, .sort(), heapq, max, min 은 쓰지 않습니다. (테스트가 확인합니다)
    - 10만 개도 빨라야 합니다. 전체 O(n log n) 입니다.

예시
    a = [1, 9, 8, 3, 4, 5]
    sift_down(a, 0, 6);  a   -> [9, 4, 8, 3, 1, 5]

    a = [5, 3, 8, 1, 2]
    heapify(a);  a           -> [8, 3, 5, 1, 2]

    heap_sort([5, 3, 8, 1, 2]) 의 과정
        heapify 후                   [8, 3, 5, 1, 2]
        8 을 끝으로, 크기 4 로 내림   [5, 3, 2, 1, | 8]
        5 를 끝으로, 크기 3 으로 내림 [3, 1, 2, | 5, 8]
        3 을 끝으로, 크기 2 로 내림   [2, 1, | 3, 5, 8]
        2 를 끝으로, 크기 1           [1, | 2, 3, 5, 8]

    a = [9, 12, 28, 32, 40, 45, 50]
    heapify(a);  a           -> [50, 40, 45, 32, 12, 9, 28]

생각하는 법
    정렬된 부분이 리스트의 "뒤쪽" 에서부터 한 칸씩 자라납니다.
    힙 정렬은 제자리 정렬이지만, 멀리 떨어진 원소끼리 바꾸므로 안정 정렬은 아닙니다.
"""


def sift_down(a: list, i: int, n: int) -> None:
    raise NotImplementedError


def heapify(a: list) -> None:
    raise NotImplementedError


def heap_sort(a: list) -> None:
    raise NotImplementedError
