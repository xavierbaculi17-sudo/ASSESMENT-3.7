"""Assessment 3.7 - Sorting Algorithms (Insertion Sort).

Full name: Francis Xavier Baculi

Rules:
  - Create two arrays: unsorted and sorted.
  - Duplicate letters are discarded.
  - Symbols (and spaces) are excluded.
"""


def create_array(full_name):
    """Make the unsorted array: letters only, duplicates discarded."""
    array = []
    for character in full_name.upper():
        if character.isalpha() and character not in array:
            array.append(character)
    return array


def insertion_sort(array):
    """Sort a copy of the array in ascending (A to Z) order using Insertion Sort."""
    result = array.copy()  # keep the unsorted array unchanged
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        # shift larger letters one place to the right
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


if __name__ == "__main__":
    full_name = "Francis Xavier Baculi"
    unsorted_array = create_array(full_name)
    sorted_array = insertion_sort(unsorted_array)

    print("Full name     :", full_name)
    print("Unsorted array:", unsorted_array)
    print("Sorted array  :", sorted_array)
