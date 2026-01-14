def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        # Swap the found minimum element with the first element
        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# -------- Main --------
n = int(input("Enter number of elements: "))
arr = list(map(int, input("Enter elements: ").split()))

sorted_arr = selection_sort(arr)

print("Sorted array:", sorted_arr)








def job_scheduling(jobs):
    # Sort jobs based on profit in descending order
    jobs.sort(key=lambda x: x[2], reverse=True)

    max_deadline = max(job[1] for job in jobs)
    slots = [-1] * max_deadline
    profit = 0

    for job in jobs:
        # Try to schedule the job before its deadline
        for j in range(job[1] - 1, -1, -1):
            if slots[j] == -1:
                slots[j] = job[0]
                profit += job[2]
                break

    return slots, profit


# -------- Main --------
n = int(input("Enter number of jobs: "))
jobs = []

print("Enter job details (id deadline profit):")
for _ in range(n):
    jid, d, p = input().split()
    jobs.append((jid, int(d), int(p)))

schedule, total_profit = job_scheduling(jobs)

print("\nJob sequence:", schedule)
print("Total profit:", total_profit)









import heapq


def prim_mst(graph, start):
    visited = set()
    pq = [(0, start, -1)]   # (weight, current_vertex, parent)
    mst = []

    while pq:
        w, u, parent = heapq.heappop(pq)

        if u in visited:
            continue

        visited.add(u)

        if parent != -1:
            mst.append((parent, u, w))

        for v, wt in graph[u]:
            if v not in visited:
                heapq.heappush(pq, (wt, v, u))

    return mst


# -------- Main --------
V = int(input("Enter number of vertices: "))
E = int(input("Enter number of edges: "))

graph = {i: [] for i in range(V)}

print("Enter edges (u v weight):")
for _ in range(E):
    u, v, w = map(int, input().split())
    graph[u].append((v, w))
    graph[v].append((u, w))

start = int(input("Enter starting vertex: "))

mst = prim_mst(graph, start)

print("\nEdges in MST:")
total = 0
for u, v, w in mst:
    print(f"{u} - {v} = {w}")
    total += w

print("Total weight of MST:", total)










def kruskal(vertices, edges):
    # Sort edges by weight
    edges.sort(key=lambda x: x[2])

    parent = list(range(vertices))
    rank = [0] * vertices

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            if rank[rx] < rank[ry]:
                parent[rx] = ry
            elif rank[rx] > rank[ry]:
                parent[ry] = rx
            else:
                parent[ry] = rx
                rank[rx] += 1

    mst = []

    for u, v, w in edges:
        if find(u) != find(v):
            union(u, v)
            mst.append((u, v, w))

    return mst


# -------- Main --------
V = int(input("Enter number of vertices: "))
E = int(input("Enter number of edges: "))

edges = []
print("Enter edges (u v weight):")
for _ in range(E):
    u, v, w = map(int, input().split())
    edges.append((u, v, w))

mst = kruskal(V, edges)

print("\nEdges in MST:")
total = 0
for u, v, w in mst:
    print(f"{u} - {v} = {w}")
    total += w

print("Total weight of MST:", total)










import heapq


def dijkstra(graph, start):
    # Initialize distances
    dist = {i: float('inf') for i in range(len(graph))}
    dist[start] = 0

    # Priority queue (min-heap)
    pq = [(0, start)]

    while pq:
        d, u = heapq.heappop(pq)

        # Skip if a better distance is already found
        if d > dist[u]:
            continue

        for v, w in graph[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], v))

    return dist


# -------- Main --------
V = int(input("Enter number of vertices: "))
E = int(input("Enter number of edges: "))

graph = {i: [] for i in range(V)}

print("Enter edges (u v weight):")
for _ in range(E):
    u, v, w = map(int, input().split())
    graph[u].append((v, w))
    graph[v].append((u, w))   # Undirected graph

start = int(input("Enter source vertex: "))

result = dijkstra(graph, start)

print("\nShortest distances from source:")
for v in result:
    print(f"{start} -> {v} = {result[v]}")






