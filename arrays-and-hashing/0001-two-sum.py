"""Problem: Two Sum

LeetCode: https://leetcode.com/problems/two-sum/
Difficulty: Easy

Approach:
Traverse the array once with enumerate and calculate target - value.
Store each previously seen value and its index in a dictionary.
If the needed complement is already stored, return both indices.

Time: O(n)
Space: O(n)

Key learning:
For pair-sum problems, ask, "Have I already seen the number I need?"
A hashmap stores values and their indices for quick complement lookups.
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    position_by_value: dict[int, int] = {}

    for index, value in enumerate(nums):
        complement = target - value
        if complement in position_by_value:
            return [position_by_value[complement], index]
        position_by_value[value] = index

    return []


if __name__ == "__main__":
    assert two_sum([3, 4, 5, 6], 7) == [0, 1]
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
