# UC7 – Analyze time complexity of Quick Sort with different input sizes

from typing import List
import time
import random


class QuickSort:
    """Class to implement Quick Sort."""

    @staticmethod
    def sort(data: List[int]) -> List[int]:
        if len(data) <= 1:
            return data

        QuickSort._quick_sort(data, 0, len(data) - 1)
        return data

    @staticmethod
    def _quick_sort(data: List[int], low: int, high: int) -> None:
        if low < high:
            pivot_index = QuickSort._partition(data, low, high)
            QuickSort._quick_sort(data, low, pivot_index - 1)
            QuickSort._quick_sort(data, pivot_index + 1, high)

    @staticmethod
    def _partition(data: List[int], low: int, high: int) -> int:
        pivot: int = data[high]
        i: int = low - 1

        for j in range(low, high):
            if data[j] <= pivot:
                i += 1
                data[i], data[j] = data[j], data[i]

        data[i + 1], data[high] = data[high], data[i + 1]
        return i + 1


def analyze_performance(sizes: List[int]) -> None:
    """Analyze execution time for Quick Sort."""
    for size in sizes:
        data: List[int] = [random.randint(1, 1000) for _ in range(size)]

        start_time: float = time.time()
        QuickSort.sort(data.copy())
        end_time: float = time.time()

        print(f"Input Size: {size}, Time Taken: {end_time - start_time:.6f} seconds")


def main() -> None:
    """Main execution function."""
    sizes: List[int] = [10, 100, 1000, 5000]

    print("Quick Sort Time Complexity Analysis:")
    analyze_performance(sizes)


if __name__ == "__main__":
    main()