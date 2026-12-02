class Solution:
    def minimumBoxes(self, n: int) -> int:
        total = 1
        base = 1
        row = 1

        while total < n:
            row += 1
            base += row
            total += base

        while total > n:
            total -= row
            row -= 1
            base -= 1

        return base + (1 if total < n else 0)