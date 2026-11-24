"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst, key=lambda value: value):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Sort a copy so the original list can be used again.
    result = list(lst)

    # Each pass moves the largest remaining item to the end.
    for end in range(len(result) - 1, 0, -1):
        swapped = False

        for index in range(end):
            # Swap adjacent items only when the left key is greater.
            # Items with equal keys keep their original order.
            if key(result[index]) > key(result[index + 1]):
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True

        # A pass with no swaps means the list is already sorted.
        if not swapped:
            break

    return result


def merge_sort(lst, key=lambda value: value):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Empty and single-item lists are already sorted.
    if len(lst) <= 1:
        return list(lst)

    # Split the list in half and sort each half recursively.
    middle = len(lst) // 2
    left = merge_sort(lst[:middle], key)
    right = merge_sort(lst[middle:], key)
    return merge(left, right, key)


def merge(left, right, key=lambda value: value):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    result = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        # Take the smaller item first. On ties, take from the left half
        # because those items appeared earlier in the original list.
        if key(left[left_index]) <= key(right[right_index]):
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1

    # Remaining items are already sorted within their half.
    result.extend(left[left_index:])
    result.extend(right[right_index:])
    return result


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    first = [42, 19, 88, 7, 31, 54, 16]
    show_results(first)

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    second = [3, 8, 12, 20, 14, 29, 35, 46]
    show_results(second)

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    for values, explanation in (
        ([], "An empty list remains empty."),
        ([2, 4, 6], "An already sorted list stays in the same order."),
        ([9, 6, 3], "A reverse-sorted list becomes ascending."),
        ([5, 2, 5, 2], "All duplicate values are retained."),
        ([10], "A single item stays in place."),
    ):
        print(f"\n{explanation}")
        show_results(values)

    print("\n=== STREAMING RECOMMENDATIONS ===")
    recommendations = [
        ("First Premiere", 95),
        ("Comedy Night", 75),
        ("Live Final", 95),
        ("New Documentary", 88),
    ]

    # Negative scores put the highest-rated titles first while keeping ties stable.
    show_results(recommendations, key=lambda item: -item[1])
    print("The two titles scored 95 kept their original relative order.")


def show_results(values, key=lambda value: value):
    """Display and verify the results of both sorting algorithms."""
    original = list(values)
    bubble_result = bubble_sort(values, key)
    merge_result = merge_sort(values, key)

    # Use Python's stable sort as a reference to check both results.
    expected = sorted(original, key=key)
    matches_expected = bubble_result == merge_result == expected

    print(f"Original:    {original}")
    print(f"Bubble Sort: {bubble_result}")
    print(f"Merge Sort:  {merge_result}")
    print(f"Both match expected order: {matches_expected}")

    assert matches_expected, "A sorting result did not match the expected order."
    assert values == original, "A sort changed the original list."


if __name__ == "__main__":
    main()