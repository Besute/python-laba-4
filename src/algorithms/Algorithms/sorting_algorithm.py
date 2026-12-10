from dataclasses import dataclass, field
from typing import Any

@dataclass
class SortingSolution:
    init_data: list[Any] = field(default_factory=list)
    sorted_data: list[Any] | None = None

    def bubble_sort(self, descending: bool=False) -> None:
        copy_data = self.init_data.copy()
        for i in range(len(copy_data)):
            for j in range(i + 1, len(copy_data)):
                if copy_data[i] > copy_data[j]:
                    copy_data[i], copy_data[j] = copy_data[j], copy_data[i]

        self.sorted_data = copy_data.copy() if not descending else copy_data.copy()[::-1]

    @staticmethod
    def merge(first_arr: list[Any], second_arr: list[Any], descending: bool) -> list[Any]:
        pointer_1 = pointer_2 = 0
        sorted_arr = []

        while pointer_1 < len(first_arr) and pointer_2 < len(second_arr):
            if first_arr[pointer_1] < second_arr[pointer_2]:
                sorted_arr.append(first_arr[pointer_1])
                pointer_1 += 1
            else:
                sorted_arr.append(second_arr[pointer_2])
                pointer_2 += 1

        while pointer_1 < len(first_arr):
            sorted_arr.append(first_arr[pointer_1])
            pointer_1 += 1

        while pointer_2 < len(second_arr):
            sorted_arr.append(second_arr[pointer_2])
            pointer_2 += 1

        return sorted_arr if not descending else sorted_arr[::-1]

    def merge_sort_alg(self, arr: list[Any], descending: bool=False) -> list[Any]:
        if len(arr) < 2:
            return arr

        arr_left = []
        arr_right = []
        for i in range(len(arr) // 2):
            arr_left.append(arr[i])

        for i in range(len(arr) // 2, len(arr)):
            arr_right.append(arr[i])

        return self.merge(self.merge_sort_alg(arr_left), self.merge_sort_alg(arr_right), descending)

    def merge_sort(self, descending: bool=False) -> list[Any]:
        copy_arr = self.init_data.copy()

        self.sorted_data = self.merge_sort_alg(copy_arr, descending)