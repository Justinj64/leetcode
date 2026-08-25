"""Problem 347: Top K Frequent Elements

LeetCode: https://leetcode.com/problems/top-k-frequent-elements/
Difficulty: Medium
Summary: Return the k integers that occur most often in the input list.
Approach: Count values in a dictionary, sort by frequency, and take the first k.
Time complexity: O(n log n)
Space complexity: O(n)
Key learnings:
- A frequency dictionary turns repeated values into sortable counts.
- A key function lets sorting use each dictionary item's count.
"""


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    frequency_by_value: dict[int, int] = {}
    for value in nums:
        frequency_by_value[value] = frequency_by_value.get(value, 0) + 1

    sorted_items = sorted(
        frequency_by_value.items(),
        key=lambda item: item[1],
        reverse=True,
    )
    return [value for value, _ in sorted_items[:k]]


if __name__ == "__main__":
    assert top_k_frequent([1, 2, 2, 3, 3, 3], 2) == [3, 2]
    assert top_k_frequent([1], 1) == [1]
