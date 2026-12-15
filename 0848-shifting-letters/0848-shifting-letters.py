class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        shift = 0
        arr = list(s)

        for i in range(len(s) - 1, -1, -1):
            shift = (shift + shifts[i]) % 26

            arr[i] = chr((ord(arr[i]) - ord('a') + shift) % 26 + ord('a'))

        return ''.join(arr)