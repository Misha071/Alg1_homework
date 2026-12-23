_SIGN = 1 << 31
_MODULUS = 1 << 32
_MASK = _MODULUS - 1


def _signed(value: int) -> int:
    return value - _MODULUS if value & _SIGN else value


class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        return self.singleNumberK(nums, 3)

    def singleNumberK(self, nums: list[int], k: int) -> int:
        """Все значения, кроме одного, встречаются ровно k раз."""
        if k < 2:
            raise ValueError("Число повторов должно быть не меньше двух")
        result = 0
        for bit in range(32):
            count = sum((num >> bit) & 1 for num in nums)
            if count % k:
                result |= 1 << bit
        return _signed(result)

    def singleNumberMasks(self, nums: list[int]) -> int:
        """Вариант для троек с двумя битовыми масками."""
        ones = twos = 0
        for num in nums:
            bits = num & _MASK
            ones = (ones ^ bits) & ~twos
            twos = (twos ^ bits) & ~ones  # Используем уже обновлённую ones.
        return _signed(ones)
