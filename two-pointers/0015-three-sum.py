"""Problem 15: 3Sum

LeetCode: https://leetcode.com/problems/3sum/
Difficulty: Medium
Summary: Find every unique triplet whose values add up to zero.
Approach: Sort the list, fix one value, and scan the rest with two pointers.
Time complexity: O(n^2)
Space complexity: O(n) auxiliary space, excluding the returned triplets.
Key learnings:
- Sorting makes pointer movement predictable from the current sum.
- Skipping duplicates prevents repeated triplets.
- Moving both pointers after a match continues the search efficiently.
"""


def three_sum(nums: list[int]) -> list[list[int]]:
    nums.sort()
    triplets: list[list[int]] = []

    for index in range(len(nums) - 2):
        if index > 0 and nums[index] == nums[index - 1]:
            continue

        left = index + 1
        right = len(nums) - 1

        while left < right:
            total = nums[index] + nums[left] + nums[right]

            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                triplets.append([nums[index], nums[left], nums[right]])
                left += 1
                right -= 1

                while left < right and nums[left] == nums[left - 1]:
                    left += 1

                while left < right and nums[right] == nums[right + 1]:
                    right -= 1

    return triplets


if __name__ == "__main__":
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert three_sum([0, 0, 0]) == [[0, 0, 0]]
