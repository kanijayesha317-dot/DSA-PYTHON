from collections import deque
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int],
                  beforeItems: List[List[int]]) -> List[int]:

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        group_graph = [[] for _ in range(m)]
        item_graph = [[] for _ in range(n)]
        group_items = [[] for _ in range(m)]

        group_indegree = [0] * m
        item_indegree = [0] * n

        for i in range(n):
            group_items[group[i]].append(i)

        for i in range(n):
            for prev in beforeItems[i]:
                if group[prev] == group[i]:
                    item_graph[prev].append(i)
                    item_indegree[i] += 1
                else:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo_sort(graph, indegree, nodes):
            q = deque()

            for node in nodes:
                if indegree[node] == 0:
                    q.append(node)

            order = []

            while q:
                node = q.popleft()
                order.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            return order

        group_order = topo_sort(
            group_graph, group_indegree, range(m)
        )

        if len(group_order) != m:
            return []

        result = []

        for g in group_order:
            items = group_items[g]

            item_order = topo_sort(
                item_graph, item_indegree, items
            )

            if len(item_order) != len(items):
                return []

            result.extend(item_order)

        return result