import heapq


def dijkstra(graph, start):
    # Distance dictionary
    distance = {node: float('inf') for node in graph}
    distance[start] = 0

    # Priority queue (min-heap)
    pq = [(0, start)]

    while pq:
        current_dist, current_node = heapq.heappop(pq)

        # If a shorter path already exists, skip
        if current_dist > distance[current_node]:
            continue

        # Explore neighbors
        for neighbor, weight in graph[current_node]:
            new_dist = current_dist + weight

            # Greedy choice
            if new_dist < distance[neighbor]:
                distance[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))

    return distance


# -------- Main Program --------
graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('A', 4), ('C', 1), ('D', 5)],
    'C': [('A', 2), ('B', 1), ('D', 8), ('E', 10)],
    'D': [('B', 5), ('C', 8), ('E', 2)],
    'E': [('C', 10), ('D', 2)]
}

start_node = 'A'
result = dijkstra(graph, start_node)

print("Shortest distance from source:", start_node)
for node in result:
    print(f"{start_node} -> {node} = {result[node]}")
