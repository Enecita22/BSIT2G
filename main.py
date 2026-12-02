def merge_sort(arr: list[str]) -> list[str]:
    if len(arr) <= 1:
        return arr.copy()

    mid = len(arr) // 2
    left_sorted = merge_sort(arr[:mid])
    right_sorted = merge_sort(arr[mid:])

    return merge(left_sorted, right_sorted)


def merge(left: list[str], right: list[str]) -> list[str]:
    merged: list[str] = []
    i = 0
    j = 0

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


def extract_unique_letters(full_name: str) -> list[str]:
    seen: set[str] = set()
    unsorted_letters: list[str] = []

    for ch in full_name:
        if ch.isalpha():
            letter = ch.upper()
            if letter not in seen:
                seen.add(letter)
                unsorted_letters.append(letter)

    return unsorted_letters


def main() -> None:
    full_name = "Jesper Monterde Enecita"

    unsorted_array = extract_unique_letters(full_name)
    sorted_array = merge_sort(unsorted_array)

    print(f"Full Name:       {full_name}")
    print(f"Unsorted Array:  {unsorted_array}")
    print(f"Sorted Array:    {sorted_array}")


if __name__ == "__main__":
    main()
