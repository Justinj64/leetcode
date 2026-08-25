"""Problem 438: Find All Anagrams in a String

LeetCode: https://leetcode.com/problems/find-all-anagrams-in-a-string/
Difficulty: Medium
Summary: Return the starting index of each substring that is an anagram of p.
Approach: Sort p and compare it with each sorted fixed-size window in s.
Time complexity: O((n - m + 1) * m log m), for window length m.
Space complexity: O(m)
Key learnings:
- Only windows with the same length as p can be anagrams.
- Sorting provides a simple canonical form for comparison.
- Window bounds must include the final possible starting index.
"""


def find_all_anagrams(s: str, p: str) -> list[int]:
    window_size = len(p)
    matching_indices: list[int] = []
    sorted_p = "".join(sorted(p))

    for index in range(len(s) - window_size + 1):
        window = s[index:index + window_size]
        sorted_window = "".join(sorted(window))
        if sorted_window == sorted_p:
            matching_indices.append(index)

    return matching_indices


if __name__ == "__main__":
    assert find_all_anagrams("cbaebabacd", "abc") == [0, 6]
    assert find_all_anagrams("abab", "ab") == [0, 1, 2]
