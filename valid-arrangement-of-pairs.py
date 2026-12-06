from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        degree = defaultdict(lambda: [0, 0])

        for start, end in pairs:
            graph[start].append(end)
            degree[start][0] += 1
            degree[end][1] += 1

        start_node = pairs[0][0]
        for node, (out_degree, in_degree) in degree.items():
            if out_degree - in_degree == 1:
                start_node = node
                break

        stack = [start_node]
        path = []
        while stack:
            while graph[stack[-1]]:
                stack.append(graph[stack[-1]].pop())
            path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
