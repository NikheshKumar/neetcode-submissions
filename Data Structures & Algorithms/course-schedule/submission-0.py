class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        premap = {i:[] for i in range(numCourses)}

        for curr, pre in prerequisites:
            premap[curr].append(pre)

        seen = set()

        def dfs(curr):
            nonlocal seen
            if curr in seen:
                return False

            if premap[curr]==[]:
                return True

            seen.add(curr)

            for pre in premap[curr]:
                if not dfs(pre):
                    return False

            seen.remove(curr)
            premap[curr] = []
            return True

        for curr in range(numCourses):
            if not dfs(curr):
                return False

        return True


        