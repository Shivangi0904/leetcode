
from collections import defaultdict, deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        # Assign a unique group to every ungrouped item
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create group and item graphs
        groupGraph = defaultdict(list)
        itemGraph = defaultdict(list)

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        for i in range(n):
            for prev in beforeItems[i]:

                # Item dependency
                itemGraph[prev].append(i)
                itemIndegree[i] += 1

                # Group dependency
                if group[prev] != group[i]:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Topological sort function
        def topo(graph, indegree, size):
            q = deque()

            for i in range(size):
                if indegree[i] == 0:
                    q.append(i)

            result = []

            while q:
                node = q.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            if len(result) == size:
                return result

            return []

        # Sort groups
        groupOrder = topo(groupGraph, groupIndegree, m)

        if not groupOrder:
            return []

        # Sort all items
        itemOrder = topo(itemGraph, itemIndegree, n)

        if not itemOrder:
            return []

        # Group items according to their topological order
        groupedItems = defaultdict(list)

        for item in itemOrder:
            groupedItems[group[item]].append(item)

        # Build final answer following group order
        ans = []

        for g in groupOrder:
            ans.extend(groupedItems[g])

        return ans
