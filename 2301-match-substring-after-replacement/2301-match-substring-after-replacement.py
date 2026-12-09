
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        graph = {}

        for a, b in mappings:
            if a not in graph:
                graph[a] = set()
            graph[a].add(b)

        n = len(s)
        m = len(sub)

        if m > n:
            return False

        for i in range(n - m + 1):
            match = True

            for j in range(m):
                if s[i + j] == sub[j]:
                    continue

                if s[i + j] not in graph.get(sub[j], set()):
                    match = False
                    break

            if match:
                return True

        return False
