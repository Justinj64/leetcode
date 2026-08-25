"""Problem 1: Two Sum

LeetCode: https://leetcode.com/problems/two-sum/
Difficulty: Easy
Summary: Find two different indices whose values add up to the target.
Approach: Store each seen value and its index, then look up each complement.
Time complexity: O(n)
Space complexity: O(n)
Key learnings:
- A hash map gives fast complement lookups.
- Check for the complement before storing the current value.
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
