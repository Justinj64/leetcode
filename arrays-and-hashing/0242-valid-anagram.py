"""Problem: Valid Anagram

LeetCode: https://leetcode.com/problems/valid-anagram/
Difficulty: Easy

Approach:
First confirm that the strings have equal lengths.
Count each character in the first string with a dictionary.
Traverse the second string and subtract from those counts.
Return False for a missing character or negative count; otherwise return True.

Time: O(n)
Space: O(k), where k is the number of unique characters.

Key learning:
Use a frequency map when collections must contain the same items and counts.
Counting and subtracting verifies that match in linear time.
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
