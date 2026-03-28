# UC4 – Handle sorting of duplicate elements correctly

from typing import List


class QuickSort:
    """Class to implement Quick Sort handling duplicates."""

    @staticmethod
    def sort(data: List[int]) -> List[int]:
        """
        Sorts list with proper handling of duplicate elements.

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
            if data[j] <= pivot:  # handles duplicates properly
                i += 1
                data[i], data[j] = data[j], data[i]

        data[i + 1], data[high] = data[high], data[i + 1]
        return i + 1


def main() -> None:
    """Main execution function."""
    data: List[int] = [5, 3, 8, 3, 9, 5, 1]

    print("Original List:", data)

    sorted_data: List[int] = QuickSort.sort(data.copy())

    print("Sorted List:", sorted_data)


if __name__ == "__main__":
    main()