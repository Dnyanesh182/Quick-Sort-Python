# UC6 – Sort custom objects using Quick Sort with key (e.g., sort by age)

from typing import List, Callable, TypeVar

T = TypeVar("T")


class Person:
    """Represents a person with name and age."""

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age

    def __repr__(self) -> str:
        return f"({self.name}, {self.age})"


class QuickSort:
    """Class to implement Quick Sort for custom objects."""

    @staticmethod
    def sort(data: List[T], key: Callable[[T], int]) -> List[T]:
        """
        Sorts objects using Quick Sort based on a key.

        :param data: List of objects
        :param key: Function to extract comparison key
        :return: Sorted list
        """
        if len(data) <= 1:
            return data

        QuickSort._quick_sort(data, 0, len(data) - 1, key)
        return data

    @staticmethod
    def _quick_sort(data: List[T], low: int, high: int, key: Callable[[T], int]) -> None:
        if low < high:
            pivot_index = QuickSort._partition(data, low, high, key)
            QuickSort._quick_sort(data, low, pivot_index - 1, key)
            QuickSort._quick_sort(data, pivot_index + 1, high, key)

    @staticmethod
    def _partition(data: List[T], low: int, high: int, key: Callable[[T], int]) -> int:
        pivot = key(data[high])
        i: int = low - 1

        for j in range(low, high):
            if key(data[j]) <= pivot:
                i += 1
                data[i], data[j] = data[j], data[i]

        data[i + 1], data[high] = data[high], data[i + 1]
        return i + 1


def main() -> None:
    """Main execution function."""
    people: List[Person] = [
        Person("Alice", 30),
        Person("Bob", 25),
        Person("Charlie", 30),
        Person("David", 20),
    ]

    print("Original List:", people)

    sorted_people: List[Person] = QuickSort.sort(
        people.copy(), key=lambda person: person.age
    )

    print("Sorted List (by age):", sorted_people)


if __name__ == "__main__":
    main()