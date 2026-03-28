# UC8 – Compare Quick Sort performance with Merge Sort and Bubble Sort

from typing import List
import time
import random


class QuickSort:
    @staticmethod
    def sort(data: List[int]) -> List[int]:
        if len(data) <= 1:
            return data
        QuickSort._quick_sort(data, 0, len(data) - 1)
        return data

    @staticmethod
    def _quick_sort(data: List[int], low: int, high: int) -> None:
        if low < high:
            pi = QuickSort._partition(data, low, high)
            QuickSort._quick_sort(data, low, pi - 1)
            QuickSort._quick_sort(data, pi + 1, high)

    @staticmethod
    def _partition(data: List[int], low: int, high: int) -> int:
        pivot = data[high]
        i = low - 1
        for j in range(low, high):
            if data[j] <= pivot:
                i += 1
                data[i], data[j] = data[j], data[i]
        data[i + 1], data[high] = data[high], data[i + 1]
        return i + 1


class MergeSort:
    @staticmethod
    def sort(data: List[int]) -> List[int]:
        if len(data) <= 1:
            return data
        mid = len(data) // 2
        left = MergeSort.sort(data[:mid])
        right = MergeSort.sort(data[mid:])
        return MergeSort._merge(left, right)

    @staticmethod
    def _merge(left: List[int], right: List[int]) -> List[int]:
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged


class BubbleSort:
    @staticmethod
    def sort(data: List[int]) -> List[int]:
        n = len(data)
        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                if data[j] > data[j + 1]:
                    data[j], data[j + 1] = data[j + 1], data[j]
                    swapped = True
            if not swapped:
                break
        return data


def compare(size: int) -> None:
    """Compare performance of sorting algorithms."""
    data: List[int] = [random.randint(1, 1000) for _ in range(size)]

    start = time.time()
    QuickSort.sort(data.copy())
    quick_time = time.time() - start

    start = time.time()
    MergeSort.sort(data.copy())
    merge_time = time.time() - start

    start = time.time()
    BubbleSort.sort(data.copy())
    bubble_time = time.time() - start

    print(f"Input Size: {size}")
    print(f"Quick Sort: {quick_time:.6f}s")
    print(f"Merge Sort: {merge_time:.6f}s")
    print(f"Bubble Sort: {bubble_time:.6f}s")
    print("-" * 40)


def main() -> None:
    """Main execution function."""
    sizes: List[int] = [100, 500, 1000]

    print("Performance Comparison of Sorting Algorithms:")
    for size in sizes:
        compare(size)


if __name__ == "__main__":
    main()