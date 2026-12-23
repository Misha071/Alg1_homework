from collections import deque


class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        _, blocked = self.schedule(numCourses, prerequisites)
        return not blocked

    def schedule(
        self, numCourses: int, prerequisites: list[list[int]]
    ) -> tuple[list[int], list[int]]:
        following = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        for course, required in prerequisites:
            following[required].append(course)
            indegree[course] += 1

        ready = deque(i for i, count in enumerate(indegree) if count == 0)
        order = []
        while ready:
            course = ready.popleft()
            order.append(course)
            for other in following[course]:
                indegree[other] -= 1
                if indegree[other] == 0:
                    ready.append(other)

        blocked = [i for i, count in enumerate(indegree) if count > 0]
        return order, blocked

    def findCycle(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        """Возвращает замкнутый путь по рёбрам графа или пустой список."""
        _, blocked = self.schedule(numCourses, prerequisites)
        if not blocked:
            return []
        remaining = set(blocked)
        # У каждой оставшейся вершины есть хотя бы один оставшийся предок.
        predecessor = {
            a: b for a, b in prerequisites if a in remaining and b in remaining
        }
        position = {}
        path = []
        course = blocked[0]
        while course not in position:
            position[course] = len(path)
            path.append(course)
            course = predecessor[course]
        cycle = path[position[course]:] + [course]
        return cycle[::-1]
