class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prereq = {i: set() for i in range(numCourses)}
        for course, pre in prerequisites:
            prereq[course].add(pre)

        visiting = set()
        done = set()

        def has_cycle(course):
            if course in visiting:
                return False
            if course in done:
                return True
            visiting.add(course)
            for pre in prereq[course]:
                if not has_cycle(pre):
                    return False
            visiting.remove(course)
            done.add(course)
            return True
        
        for course in range(numCourses):
            if not has_cycle(course):
                return False
        return True