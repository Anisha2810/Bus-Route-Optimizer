

from collections import deque
import heapq
import time


# BFS: Finds the route with the minimum number of edges
def bfs_shortest_route(graph, source, destination):

    start_time = time.perf_counter()

    queue = deque([[source]])
    visited = {source}

    while queue:
        path = queue.popleft()
        current = path[-1]

        if current == destination:
            execution_time = time.perf_counter() - start_time
            return {
                "path": path,
                "distance": sum(
                    graph[path[i]][path[i + 1]]["weight"]
                    for i in range(len(path) - 1)
                ),
                "stops": len(path) - 1,
                "execution_time": execution_time
            }

        for neighbour in graph.neighbors(current):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(path + [neighbour])

    return None


# Dijkstra: Finds the minimum-distance route
def dijkstra_shortest_route(graph, source, destination):

    start_time = time.perf_counter()

    priority_queue = [(0, source, [source])]
    visited = set()

    while priority_queue:
        distance, current, path = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)

        if current == destination:
            execution_time = time.perf_counter() - start_time
            return {
                "path": path,
                "distance": distance,
                "stops": len(path) - 1,
                "execution_time": execution_time
            }

        for neighbour in graph.neighbors(current):
            if neighbour not in visited:
                edge_weight = graph[current][neighbour]["weight"]

                heapq.heappush(
                    priority_queue,
                    (
                        distance + edge_weight,
                        neighbour,
                        path + [neighbour]
                    )
                )

    return None
