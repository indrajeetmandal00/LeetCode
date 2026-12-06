class Solution:
    def uniformArray(self, A: list[int]) -> bool:
        m=min(A)
        if m%2==1:
            return True
        for x in A:
            if x%2==1:
                return False
        return True
        