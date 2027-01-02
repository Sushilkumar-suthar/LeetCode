class Solution:
    def secondHighest(self, s: str) -> int:
        largest = -1
        secondLargest = -1

        for ch in s:
            if ch.isdigit():
                digit = int(ch)

                if digit > largest:
                    secondLargest = largest
                    largest = digit

                elif digit < largest and digit > secondLargest:
                    secondLargest = digit

        return secondLargest