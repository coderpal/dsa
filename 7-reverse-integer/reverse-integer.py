class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        number = abs(x)
        answer = 0
        limit = 2**31 - 1   # largest 32-bit signed integer

        while number > 0:
            digit = number % 10
            number //= 10

            # would answer * 10 + digit go past the limit?
            if answer > (limit - digit) // 10:
                return 0

            answer = answer * 10 + digit

        return sign * answer