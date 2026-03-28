# UC10 – Refactor Quick Sort implementation using clean code practices and reusable functions

from typing import List, TypeVar, Callable, Optional

T = TypeVar("T")


class QuickSort:
    """Refactored, generic Quick Sort implementation."""

    @staticmethod
    def sort(
        data: List[T],
        key: Optional[Callable[[T], int]] = None,
        reverse: bool = False,
    ) -> List[T]:
        """
        Generic Quick Sort with key and reverse support.

        :param data: List of elements
        :param key: Optional key function
        :param reverse: Sort descending if True
        :return: Sorted list
        """
        if len(data) <= 1:
            return data

        key_func: Callable[[T], int] = key if key else lambda x: x

        QuickSort._quick_sort(data, 0, len(data) - 1, key_func, reverse)
        return data

    @staticmethod
    def _quick_sort(
        data: List[T],
        low: int,
        high: int,
        key: Callable[[T], int],
        reverse: bool,
    ) -> None:
        if low < high:
            pivot_index = QuickSort._partition(data, low, high, key, reverse)
            QuickSort._quick_sort(data, low, pivot_index - 1, key, reverse)
            QuickSort._quick_sort(data, pivot_index + 1, high, key, reverse)

    @staticmethod
    def _partition(
        data: List[T],
        low: int,
        high: int,
        key: Callable[[T], int],
        reverse: bool,
    ) -> int:
        pivot = key(data[high])
        i: int = low - 1

        for j in range(low, high):
            current = key(data[j])

            should_swap: bool = (
                current <= pivot if not reverse else current >= pivot
            )

            if should_swap:
                i += 1
                data[i], data[j] = data[j], data[i]

        data[i + 1], data[high] = data[high], data[i + 1]
        return i + 1


def main() -> None:
    """Main execution function."""
    data: List[int] = [64, 34, 25, 12, 22, 11, 90]

    print("Original List:", data)

    asc_sorted = QuickSort.sort(data.copy())
    desc_sorted = QuickSort.sort(data.copy(), reverse=True)

    print("Ascending:", asc_sorted)
    print("Descending:", desc_sorted)


if __name__ == "__main__":
    main()