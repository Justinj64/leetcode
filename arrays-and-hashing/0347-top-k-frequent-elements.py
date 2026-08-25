"""Problem: Top K Frequent Elements

LeetCode: https://leetcode.com/problems/top-k-frequent-elements/
Difficulty: Medium

Approach:
Build a frequency dictionary for all numbers.
Sort the unique values by their frequencies in descending order.
Return the first k values from that ranking.

Time: O(n + m log m), where m is the number of unique values.
Space: O(m)

Key learning:
Separate the work into counting frequencies and then ranking by frequency.
Here, k is how many top elements to return, not a minimum frequency.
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
