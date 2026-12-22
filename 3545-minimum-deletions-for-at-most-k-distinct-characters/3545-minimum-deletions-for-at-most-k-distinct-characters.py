class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = [0] * 26

        for ch in s:
            freq[ord(ch) - ord('a')] += 1
        freq = [f for f in freq if f > 0]
        freq.sort()
        ans = 0
        for i in range(len(freq) - k):
            ans += freq[i]

        return ans