"""Problem: Contains Duplicate

LeetCode: https://leetcode.com/problems/contains-duplicate/
Difficulty: Easy

Approach:
Use a set to track values already seen while traversing the array once.
Return True if a value is already in the set; otherwise, add it.
Return False if the traversal finishes without finding a duplicate.

Time: O(n)
Space: O(n)

Key learning:
Use a set when the only question is whether a value has been seen before.
A dictionary is unnecessary when no value or frequency needs to be stored.
"""


def contains_duplicate(nums: list[int]) -> bool:
    seen: set[int] = set()

    for value in nums:
        if value in seen:
            return True
        seen.add(value)

    return False


if __name__ == "__main__":
    assert contains_duplicate([1, 2, 3, 3]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False
