class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        return any(s == "".join(words[:i]) for i in range(1, len(words) + 1))