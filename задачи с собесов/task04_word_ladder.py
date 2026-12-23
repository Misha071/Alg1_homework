def _encode(word: str) -> int:
    code = 0
    for letter in word:
        code = code * 26 + ord(letter) - ord("a")
    return code


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        if beginWord == endWord:
            return 1
        length = len(beginWord)
        if len(endWord) != length:
            return 0
        unused = {_encode(word) for word in wordList if len(word) == length}
        start, goal = _encode(beginWord), _encode(endWord)
        if goal not in unused:
            return 0

        front, back = {start}, {goal}
        unused.discard(start)
        unused.remove(goal)
        # Одно слово плюс суммарное число уже пройденных рёбер с обоих концов.
        steps = 1
        while front and back:
            if len(front) > len(back):
                front, back = back, front
            next_front = set()
            for word in front:
                place = 1
                for _ in range(length):
                    old = (word // place) % 26
                    for new in range(26):
                        if new == old:
                            continue
                        neighbor = word + (new - old) * place
                        if neighbor in back:
                            return steps + 1
                        if neighbor in unused:
                            unused.remove(neighbor)
                            next_front.add(neighbor)
                    place *= 26
            front = next_front
            steps += 1
        return 0
