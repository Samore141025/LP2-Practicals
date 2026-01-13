# -------- DFS with Tree Display --------

def print_tree(tree, node, prefix="", is_last=True):
    print(prefix + ("└── " if is_last else "├── ") + str(node))
    children = tree[node]

    for i, child in enumerate(children):
        new_prefix = prefix + ("    " if is_last else "│   ")
        print_tree(tree, child, new_prefix, i == len(children) - 1)


def dfs(tree, node, visited):
    visited.add(node)
    print(node, end=" ")

    for child in tree[node]:
        if child not in visited:
            dfs(tree, child, visited)


# -------- Main --------
n = int(input("Enter number of nodes: "))

tree = {i: [] for i in range(n)}

print("\nEnter edges (parent child):")
for _ in range(n - 1):
    u, v = map(int, input().split())
    tree[u].append(v)

root = int(input("\nEnter root node: "))

print("\nTree Structure:\n")
print_tree(tree, root)

print("\nDFS Traversal:")
visited = set()
dfs(tree, root, visited)







# -------- BFS on User-Defined Tree --------

from collections import deque


def bfs(tree, start):
    visited = set()
    queue = deque()

    visited.add(start)
    queue.append(start)

    while queue:
        node = queue.popleft()
        print(node, end=" ")

        for child in tree[node]:
            if child not in visited:
                visited.add(child)
                queue.append(child)


# -------- Main --------
n = int(input("Enter number of nodes: "))

tree = {}
for i in range(n):
    tree[i] = []

print("\nEnter edges (parent child):")
for _ in range(n - 1):
    u, v = map(int, input().split())
    tree[u].append(v)
    tree[v].append(u)   # Undirected tree

start = int(input("\nEnter root node: "))

print("\nBFS Traversal:")
bfs(tree, start)

