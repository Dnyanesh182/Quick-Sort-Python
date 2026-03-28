# UC1 – Implement basic Quick Sort to sort an array in ascending order using divide and conquer

from typing import List


class QuickSort:
    """Class to implement Quick Sort."""

    @staticmethod
    def sort(data: List[int]) -> List[int]:
        """
        Sorts a list in ascending order using Quick Sort.

        :param data: List of integers
        :return: Sorted list
        """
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


def main() -> None:
    """Main execution function."""
    data: List[int] = [64, 34, 25, 12, 22, 11, 90]

    print("Original List:", data)

    sorted_data: List[int] = QuickSort.sort(data.copy())

    print("Sorted List:", sorted_data)


if __name__ == "__main__":
    main()