from collections.abc import Iterator


class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        return list(self.combinations(candidates, target))

    def combinations(
        self, candidates: list[int], target: int, reuse: bool = True
    ) -> Iterator[list[int]]:
        numbers = sorted(candidates)
        path = []

        def search(start: int, remaining: int) -> Iterator[list[int]]:
            if remaining == 0:
                yield path.copy()
                return
            for i in range(start, len(numbers)):
                value = numbers[i]
                if value > remaining:
                    break
                path.append(value)
                yield from search(i if reuse else i + 1, remaining - value)
                path.pop()

        yield from search(0, target)

    def combinationStats(self, candidates: list[int], target: int) -> tuple[int, int]:
        """Число комбинаций и минимум слагаемых. При отсутствии ответа — (0, -1)."""
        ways = [0] * (target + 1)
        best = [target + 1] * (target + 1)
        ways[0], best[0] = 1, 0
        for value in candidates:
            for total in range(value, target + 1):
                ways[total] += ways[total - value]
                best[total] = min(best[total], best[total - value] + 1)
        return ways[target], best[target] if ways[target] else -1
