from heapq import heappop, heappush


class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        count, _ = self.assignRooms(intervals)
        return count

    def assignRooms(self, intervals: list[list[int]]) -> tuple[int, list[int]]:
        """Возвращает количество комнат и их номера в исходном порядке встреч."""
        rooms = []
        assignment = [0] * len(intervals)
        for i in sorted(range(len(intervals)), key=lambda i: intervals[i][0]):
            start, end = intervals[i]
            if rooms and rooms[0][0] <= start:
                _, room = heappop(rooms)
            else:
                room = len(rooms) + 1
            heappush(rooms, (end, room))
            assignment[i] = room
        return len(rooms), assignment
