# UC3 – Count number of comparisons performed during partitioning

from typing import List, Tuple


class QuickSort:
    """Class to implement Quick Sort with comparison counting."""

    @staticmethod
    def sort(data: List[int]) -> Tuple[List[int], int]:
        """
        Sorts list and counts comparisons.

        :param data: List of integers
        :return: Tuple of (sorted list, comparison count)
        """
        if len(data) <= 1:
            return data, 0

        comparisons: int = 0
        QuickSort._quick_sort(data, 0, len(data) - 1, comparisons)
        return data, QuickSort._comparison_count

    _comparison_count: int = 0

    @staticmethod
    def _quick_sort(data: List[int], low: int, high: int, _: int) -> None:
        if low < high:
            pivot_index = QuickSort._partition(data, low, high)
            QuickSort._quick_sort(data, low, pivot_index - 1, _)
            QuickSort._quick_sort(data, pivot_index + 1, high, _)

    @staticmethod
    def _partition(data: List[int], low: int, high: int) -> int:
        pivot: int = data[high]
        i: int = low - 1

        for j in range(low, high):
            QuickSort._comparison_count += 1
            if data[j] <= pivot:
                i += 1
                data[i], data[j] = data[j], data[i]

        data[i + 1], data[high] = data[high], data[i + 1]
        return i + 1


def main() -> None:
    """Main execution function."""
    data: List[int] = [64, 34, 25, 12, 22, 11, 90]

    print("Original List:", data)

    sorted_data, comparisons = QuickSort.sort(data.copy())

    print("Sorted List:", sorted_data)
    print("Total Comparisons:", comparisons)


if __name__ == "__main__":
    main()