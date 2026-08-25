"""Problem: 3Sum

LeetCode: https://leetcode.com/problems/3sum/
Difficulty: Medium

Approach:
Sort the array, then fix one value with an outer loop.
Use left and right pointers over the remaining values.
Move left for a small sum, right for a large sum, and both for a zero sum.
Skip duplicates so the same value-triplet is not returned more than once.

Time: O(n^2)
Space: O(1) auxiliary space, excluding output and depending on sorting.

Key learning:
After fixing a, 3Sum becomes 2Sum: a + b + c = 0, so b + c = -a.
Sorting guides pointer movement. Repeated values may appear inside a valid
triplet, but the same completed triplet must not be returned multiple times.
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
