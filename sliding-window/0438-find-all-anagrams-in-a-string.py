"""Problem: Find All Anagrams in a String

LeetCode: https://leetcode.com/problems/find-all-anagrams-in-a-string/
Difficulty: Medium

Approach:
Set the window size to len(p) and sort p once.
Slice every complete fixed-size window from s and sort that window.
If the sorted values match, append the window's starting index.

Time: O(n * k log k), where k = len(p).
Space: O(k) for the temporary window and sorted values.

Key learning:
A fixed-size window moves its starting index one position at a time.
There are len(s) - window_size + 1 valid starts because every window must
contain enough characters to reach the full window size.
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
