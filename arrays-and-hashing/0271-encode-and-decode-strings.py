"""Problem: Encode and Decode Strings

LeetCode: https://leetcode.com/problems/encode-and-decode-strings/
Difficulty: Medium

Approach:
Encode each string as its length, a # delimiter, and the string itself.
To decode, read the length before # and then read exactly that many characters.
Append the recovered word and move to the start of the next encoded chunk.

Time: O(n), where n is the total number of characters across all strings.
Space: O(n) for the encoded or decoded output.

Key learning:
A delimiter alone is ambiguous when the data can contain that delimiter.
A length prefix tells the decoder exactly how many characters to read.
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
        # Move to the start of the next chunk after reading the current word.
        index = word_end

    return strings


if __name__ == "__main__":
    examples = [["Hello", "World"], ["", "a#b"], []]
    for example in examples:
        assert decode(encode(example)) == example
