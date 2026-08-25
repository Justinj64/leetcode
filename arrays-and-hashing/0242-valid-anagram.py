"""Problem 242: Valid Anagram

LeetCode: https://leetcode.com/problems/valid-anagram/
Difficulty: Easy
Summary: Check whether two strings contain exactly the same character counts.
Approach: Count the first string's characters, then subtract for the second.
Time complexity: O(n)
Space complexity: O(k), where k is the number of distinct characters.
Key learnings:
- Different lengths cannot form anagrams.
- Character counts catch differences that membership checks alone miss.
"""


def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    counts: dict[str, int] = {}
    for value in s:
        counts[value] = counts.get(value, 0) + 1

    for value in t:
        if value not in counts:
            return False

        counts[value] -= 1
        if counts[value] < 0:
            return False

    return True


if __name__ == "__main__":
    assert is_anagram("racecar", "carrace") is True
    assert is_anagram("rat", "car") is False
