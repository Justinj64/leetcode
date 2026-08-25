"""Problem 49: Group Anagrams

LeetCode: https://leetcode.com/problems/group-anagrams/
Difficulty: Medium
Summary: Group words that contain the same letters with the same frequencies.
Approach: Use each word's sorted letters as a dictionary key for its group.
Time complexity: O(n * k log k), where k is the longest word length.
Space complexity: O(n * k)
Key learnings:
- Anagrams share the same sorted representation.
- A dictionary can collect several values under one normalized key.
"""


def group_anagrams(strings: list[str]) -> list[list[str]]:
    groups_by_sorted_word: dict[str, list[str]] = {}

    for value in strings:
        normalized_value = "".join(sorted(value))
        if normalized_value in groups_by_sorted_word:
            groups_by_sorted_word[normalized_value].append(value)
        else:
            groups_by_sorted_word[normalized_value] = [value]

    return list(groups_by_sorted_word.values())


if __name__ == "__main__":
    assert group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]) == [
        ["eat", "tea", "ate"],
        ["tan", "nat"],
        ["bat"],
    ]
    assert group_anagrams([""]) == [[""]]
