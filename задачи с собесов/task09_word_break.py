from typing import Optional


class Solution:
    @staticmethod
    def _predecessors(s: str, wordDict: list[str]) -> list[int]:
        words = set(wordDict)
        lengths = sorted({len(word) for word in words if word})
        previous = [-1] * (len(s) + 1)
        previous[0] = 0
        for end in range(1, len(s) + 1):
            for length in lengths:
                start = end - length
                if start < 0:
                    break
                if previous[start] != -1 and s[start:end] in words:
                    previous[end] = start
                    break
        return previous

    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        return self._predecessors(s, wordDict)[-1] != -1

    def splitWords(self, s: str, wordDict: list[str]) -> Optional[list[str]]:
        """Возвращает одно разбиение или None, если разбиение невозможно."""
        previous = self._predecessors(s, wordDict)
        end = len(s)
        if previous[end] == -1:
            return None
        parts = []
        while end:
            start = previous[end]
            parts.append(s[start:end])
            end = start
        return parts[::-1]
