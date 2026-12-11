from dataclasses import dataclass, field
from algorithms.Structures.node import ListNode

@dataclass
class BinaryTree:
    __heap: list[int | float] = field(default_factory=list)
    acc_of_elements: int = 0

    def __sift_down(self, i: int):
        left_child = 2 * i + 1
        right_child = 2 * i + 2
        mn_index = i
        if left_child < len(self.__heap) and right_child < len(self.__heap) and self.__heap[left_child] > self.__heap[right_child]:
            mn_index = right_child
        elif left_child < len(self.__heap) and right_child < len(self.__heap) and self.__heap[left_child] <= self.__heap[right_child]:
            mn_index = left_child
        elif left_child < len(self.__heap):
            mn_index = left_child

        if mn_index != i and self.__heap[i] > self.__heap[mn_index]:
            self.__heap[mn_index], self.__heap[i] = self.__heap[i], self.__heap[mn_index]
            self.__sift_down(mn_index)


    def __sift_up(self, i: int) -> None:
        parent = (i - 1) // 2
        if parent >= 0 and self.__heap[parent] > self.__heap[i]:
            self.__heap[parent], self.__heap[i] = self.__heap[i], self.__heap[parent]
            self.__sift_up(parent)

    def heappush(self, element: int | float) -> None:
        """Push element into heap"""

        if type(element) not in (int, float):
            raise TypeError("Elements must be integers or floats")

        self.__heap.append(element)
        self.__sift_up(len(self.__heap) - 1)

    def first(self) -> int | float:
        """See the first element in heap"""

        return self.__heap[0]

    def get(self) -> int | float:
        """Extract the first element in heap"""

        if len(self.__heap) == 0:
            raise IndexError("The heap is empty")

        element = self.__heap[0]

        self.__heap[0], self.__heap[-1] = self.__heap[-1], self.__heap[0]
        self.__heap.pop()
        self.__sift_down(0)

        return element

    def __len__(self) -> int:
        return len(self.__heap)

    def __iter__(self):
        return iter(self.__heap)

    def __bool__(self):
        return bool(self.__heap)

    @property
    def data(self):
        return tuple(self.__heap.copy())

@dataclass
class Queue:
    __head: ListNode | None = None
    __tail: ListNode | None = None

    def add(self, element: ListNode) -> None:
        if self.__head is None:
            self.__head = element
            self.__tail = element
            return

        self.__tail.next = element
        self.__tail = self.__tail.next

    def get(self) -> int | float:
        if self.__head is None:
            raise IndexError('Queue is empty')
        elem = self.__head.val
        self.__head = self.__head.next
        if self.__head is None:
            self.__tail = None
        return elem