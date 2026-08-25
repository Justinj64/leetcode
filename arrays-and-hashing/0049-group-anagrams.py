"""Problem: Group Anagrams

LeetCode: https://leetcode.com/problems/group-anagrams/
Difficulty: Medium

Approach:
Sort the characters in each word to create a normalized representation.
Use that sorted word as a dictionary key and append the original word.
Return the dictionary values containing the completed groups.

Time: O(n * m log m), where m is the average word length.
Space: O(n * m)

Key learning:
To group related values, find a common representation for a hashmap key.
All anagrams produce the same sorted string.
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
