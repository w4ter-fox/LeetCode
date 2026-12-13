from collections import defaultdict
from typing import List

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = defaultdict(list)
        for u, v in prerequisites:
            graph[v].append(u)

        state = [0] * numCourses

        def dfs(curr: int) -> bool:
            if state[curr] == 1:
                return False
            if state[curr] == 2:
                return True

            state[curr] = 1

            for neigh in graph[curr]:
                if not dfs(neigh):
                    return False

            state[curr] = 2
            return True

        for i in range(numCourses):
            if state[i] == 0:
                if not dfs(i):
                    return False

        return True
