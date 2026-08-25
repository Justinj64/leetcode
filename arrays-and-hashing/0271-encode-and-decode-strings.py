"""Problem 271: Encode and Decode Strings

LeetCode: https://leetcode.com/problems/encode-and-decode-strings/
Difficulty: Medium
Summary: Convert a list of strings to one string and recover the original list.
Approach: Prefix each value with its length and a # separator, then parse it.
Time complexity: O(c), where c is the total number of characters.
Space complexity: O(c)
Key learnings:
- Length prefixes safely handle separators inside the original strings.
- The decoder advances by the parsed length instead of searching for an ending.
- This format also supports empty strings.
"""


def encode(strings: list[str]) -> str:
    encoded_parts: list[str] = []
    for value in strings:
        encoded_parts.append(f"{len(value)}#{value}")
    return "".join(encoded_parts)


def decode(encoded_string: str) -> list[str]:
    strings: list[str] = []
    index = 0

    while index < len(encoded_string):
        separator_index = encoded_string.find("#", index)
        length = int(encoded_string[index:separator_index])
        word_start = separator_index + 1
        word_end = word_start + length
        strings.append(encoded_string[word_start:word_end])
        index = word_end

    return strings


if __name__ == "__main__":
    examples = [["Hello", "World"], ["", "a#b"], []]
    for example in examples:
        assert decode(encode(example)) == example
