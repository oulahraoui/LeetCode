class Solution:
    def mySqrt(self, x: int) -> int:
        self.x = x
        i = 1
        while i <= x / i:
            i += 1
        return i - 1
        