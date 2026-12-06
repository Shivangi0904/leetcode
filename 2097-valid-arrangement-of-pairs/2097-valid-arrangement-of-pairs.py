
class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        from collections import defaultdict

        graph = defaultdict(list)
        degree = defaultdict(int)

        # Build directed graph
        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1
            degree[v] -= 1

        # Find starting node
        start = pairs[0][0]

        for node in degree:
            if degree[node] == 1:
                start = node
                break

        # Hierholzer's algorithm
        stack = [start]
        path = []

        while stack:
            node = stack[-1]

            if graph[node]:
                nei = graph[node].pop()
                stack.append(nei)
            else:
                path.append(stack.pop())

        path.reverse()

        # Convert nodes into pairs
        ans = []

        for i in range(len(path) - 1):
            ans.append([path[i], path[i + 1]])

        return ans
