from heapq import heappop, heappush


class MedianFinder:
    def __init__(self):
        # heapq извлекает минимум. Смена знака даёт максимум меньшей половины.
        self._lower: list[int] = []
        self._upper: list[int] = []

    def addNum(self, num: int) -> None:
        lower, upper = self._lower, self._upper
        if not lower or num <= -lower[0]:
            heappush(lower, -num)
        else:
            heappush(upper, num)

        if len(lower) > len(upper) + 1:
            heappush(upper, -heappop(lower))
        elif len(upper) > len(lower):
            heappush(lower, -heappop(upper))

    def findMedian(self) -> float:
        if not self._lower:
            raise ValueError("У пустого потока нет медианы")
        if len(self._lower) > len(self._upper):
            return float(-self._lower[0])
        return (-self._lower[0] + self._upper[0]) / 2
