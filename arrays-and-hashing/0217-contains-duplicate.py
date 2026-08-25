"""Problem 217: Contains Duplicate

LeetCode: https://leetcode.com/problems/contains-duplicate/
Difficulty: Easy
Summary: Determine whether any integer appears more than once in the list.
Approach: Track values in a set and stop when a value is already present.
Time complexity: O(n)
Space complexity: O(n)
Key learnings:
- Sets provide fast average-case membership checks.
- Returning early avoids scanning unnecessary values.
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
