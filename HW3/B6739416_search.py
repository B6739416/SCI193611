from collections import deque
import heapq

graph = {
    'Arad': {
        'Zerind': 75,
        'Timisoara': 118,
        'Sibiu': 140
    },

    'Zerind': {
        'Arad': 75,
        'Oradea': 71
    },

    'Oradea': {
        'Zerind': 71,
        'Sibiu': 151
    },

    'Timisoara': {
        'Arad': 118,
        'Lugoj': 111
    },

    'Lugoj': {
        'Timisoara': 111,
        'Mehadia': 70
    },

    'Mehadia': {
        'Lugoj': 70,
        'Drobeta': 75
    },

    'Drobeta': {
        'Mehadia': 75,
        'Craiova': 120
    },

    'Craiova': {
        'Drobeta': 120,
        'Rimnicu Vilcea': 146,
        'Pitesti': 138
    },

    'Sibiu': {
        'Arad': 140,
        'Oradea': 151,
        'Fagaras': 99,
        'Rimnicu Vilcea': 80
    },

    'Rimnicu Vilcea': {
        'Sibiu': 80,
        'Craiova': 146,
        'Pitesti': 97
    },

    'Fagaras': {
        'Sibiu': 99,
        'Bucharest': 211
    },

    'Pitesti': {
        'Rimnicu Vilcea': 97,
        'Craiova': 138,
        'Bucharest': 101
    },

    'Bucharest': {
        'Fagaras': 211,
        'Pitesti': 101,
        'Giurgiu': 90,
        'Urziceni': 85
    },

    'Giurgiu': {
        'Bucharest': 90
    },

    'Urziceni': {
        'Bucharest': 85,
        'Hirsova': 98,
        'Vaslui': 142
    },

    'Hirsova': {
        'Urziceni': 98,
        'Eforie': 86
    },

    'Eforie': {
        'Hirsova': 86
    },

    'Vaslui': {
        'Urziceni': 142,
        'Iasi': 92
    },

    'Iasi': {
        'Vaslui': 92,
        'Neamt': 87
    },

    'Neamt': {
        'Iasi': 87
    }
}

start = 'Arad'
goal = 'Vaslui'

# 1.Breadth-First Tree Search

def bfs_tree_search(graph, start, goal):

    queue = [(start, [start], 0)]

    while queue:

        node, path, cost = queue.pop(0)

        if node == goal:
            return path, cost

        for neighbor, edge_cost in graph[node].items():

            new_path = path + [neighbor]
            new_cost = cost + edge_cost

            queue.append((neighbor, new_path, new_cost))

    return None, None


path, cost = bfs_tree_search(graph, start, goal)

print("BFS Tree Search")
print("Path:", " -> ".join(path))
print("Cost:", cost)

# 2. Depth-First Tree Search

def dfs_tree_search(graph, start, goal):

    stack = [(start, [start], 0)]

    while stack:

        node, path, cost = stack.pop()

        if node == goal:
            return path, cost

        for neighbor, edge_cost in graph[node].items():

            if neighbor not in path:
                new_path = path + [neighbor]
                new_cost = cost + edge_cost

                stack.append((neighbor, new_path, new_cost))

    return None, None

path, cost = dfs_tree_search(graph, start, goal)

print("DFS Tree Search")
print("Path:", " -> ".join(path))
print("Cost:", cost)

# 3. Breadth-First Search

def bfs_graph_search(graph, start, goal):

    queue = deque()

    queue.append((start, [start], 0))

    visited = set()

    while queue:

        node, path, cost = queue.popleft()

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            return path, cost

        for neighbor, edge_cost in graph[node].items():

            if neighbor not in visited:

                new_path = path + [neighbor]
                new_cost = cost + edge_cost

                queue.append((neighbor, new_path, new_cost))

    return None, None


path, cost = bfs_graph_search(graph, start, goal)

print("BFS Graph Search")
print("Path:", " -> ".join(path))
print("Cost:", cost)

# 4. Depth-First Graph Search

def dfs_graph_search(graph, start, goal):

    stack = [(start, [start], 0)]

    visited = set()

    while stack:

        node, path, cost = stack.pop()

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            return path, cost

        for neighbor, edge_cost in reversed(list(graph[node].items())):

            if neighbor not in visited:

                new_path = path + [neighbor]
                new_cost = cost + edge_cost

                stack.append((neighbor, new_path, new_cost))

    return None, None


path, cost = dfs_graph_search(graph, start, goal)

print("DFS Graph Search")
print("Path:", " -> ".join(path))
print("Cost:", cost)

# 5. Best-First Graph Search

h = {
    'Arad': 645,
    'Zerind': 717,
    'Oradea': 646,
    'Timisoara': 763,
    'Lugoj': 704,
    'Mehadia': 634,
    'Drobeta': 514,
    'Craiova': 425,
    'Sibiu': 505,
    'Rimnicu Vilcea': 425,
    'Fagaras': 454,
    'Pitesti': 328,
    'Bucharest': 227,
    'Giurgiu': 317,
    'Urziceni': 142,
    'Hirsova': 228,
    'Eforie': 314,
    'Vaslui': 0,
    'Iasi': 92,
    'Neamt': 179
}

def best_first_graph_search(graph, h, start, goal):

    priority_queue = []

    heapq.heappush(
        priority_queue,
        (h[start], start, [start], 0)
    )

    visited = set()

    while priority_queue:

        f, node, path, cost = heapq.heappop(priority_queue)

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            return path, cost

        for neighbor, edge_cost in graph[node].items():

            if neighbor not in visited:

                new_path = path + [neighbor]
                new_cost = cost + edge_cost

                heapq.heappush(
                    priority_queue,
                    (h[neighbor], neighbor, new_path, new_cost)
                )

    return None, None


path, cost = best_first_graph_search(
    graph, h, start, goal
)

print("Best First Graph Search")
print("Path:", " -> ".join(path))
print("Cost:", cost)

# 6. Uniform Cost Search

def uniform_cost_search(graph, start, goal):

    priority_queue = []

    heapq.heappush(
        priority_queue,
        (0, start, [start])
    )

    visited = set()

    while priority_queue:

        cost, node, path = heapq.heappop(priority_queue)

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            return path, cost

        for neighbor, edge_cost in graph[node].items():

            if neighbor not in visited:

                new_cost = cost + edge_cost
                new_path = path + [neighbor]

                heapq.heappush(
                    priority_queue,
                    (new_cost, neighbor, new_path)
                )

    return None, None


path, cost = uniform_cost_search(
    graph, start, goal
)

print("Uniform Cost Search")
print("Path:", " -> ".join(path))
print("Cost:", cost)

# 7. Depth-Limited Search

def depth_limited_search(graph, start, goal, limit):

    def dfs(node, path, cost, depth):

        if node == goal:
            return path, cost

        if depth == limit:
            return None, None

        for neighbor, edge_cost in graph[node].items():

            if neighbor not in path:

                result_path, result_cost = dfs(
                    neighbor,
                    path + [neighbor],
                    cost + edge_cost,
                    depth + 1
                )

                if result_path is not None:
                    return result_path, result_cost

        return None, None

    return dfs(start, [start], 0, 0)


path, cost = depth_limited_search(
    graph,
    start,
    goal,
    limit=5
)

print("Depth Limited Search")
print("Path:", " -> ".join(path))
print("Cost:", cost)

# 8. Iterative Deepening Search

def iterative_deepening_search(graph, start, goal):

    depth = 0

    while True:

        path, cost = depth_limited_search(
            graph,
            start,
            goal,
            depth
        )

        if path is not None:
            return path, cost, depth

        depth += 1


path, cost, depth = iterative_deepening_search(
    graph, start, goal
)

print("Iterative Deepening Search")
print("Depth:", depth)
print("Path:", " -> ".join(path))
print("Cost:", cost)

# 9. Greedy Best-First Search

def greedy_best_first_search(graph, h, start, goal):

    priority_queue = []

    heapq.heappush(
        priority_queue,
        (h[start], start, [start], 0)
    )

    visited = set()

    while priority_queue:

        _, node, path, cost = heapq.heappop(priority_queue)

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            return path, cost

        for neighbor, edge_cost in graph[node].items():

            if neighbor not in visited:

                new_path = path + [neighbor]
                new_cost = cost + edge_cost

                heapq.heappush(
                    priority_queue,
                    (
                        h[neighbor],
                        neighbor,
                        new_path,
                        new_cost
                    )
                )

    return None, None


path, cost = greedy_best_first_search(
    graph, h, start, goal
)

print("Greedy Best First Search")
print("Path:", " -> ".join(path))
print("Cost:", cost)

# 10. A* Search

def a_star_search(graph, h, start, goal):

    priority_queue = []

    heapq.heappush(
        priority_queue,
        (h[start], 0, start, [start])
    )

    visited = set()

    while priority_queue:

        f, g, node, path = heapq.heappop(priority_queue)

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            return path, g

        for neighbor, edge_cost in graph[node].items():

            if neighbor not in visited:

                new_g = g + edge_cost
                new_f = new_g + h[neighbor]

                new_path = path + [neighbor]

                heapq.heappush(
                    priority_queue,
                    (
                        new_f,
                        new_g,
                        neighbor,
                        new_path
                    )
                )

    return None, None


path, cost = a_star_search(
    graph, h, start, goal
)

print("A* Search")
print("Path:", " -> ".join(path))
print("Cost:", cost)

# 11. Recursive Best-First Search

def rbfs(graph, h, start, goal):

    def recursive_best_first(
        node,
        path,
        g,
        f_limit
    ):

        if node == goal:
            return path, g, f_limit

        successors = []

        for neighbor, edge_cost in graph[node].items():

            if neighbor not in path:

                new_g = g + edge_cost
                new_f = max(
                    new_g + h[neighbor],
                    g + h[node]
                )

                successors.append(
                    [
                        new_f,
                        neighbor,
                        path + [neighbor],
                        new_g
                    ]
                )

        if not successors:
            return None, float('inf'), f_limit

        while True:

            successors.sort(
                key=lambda x: x[0]
            )

            best = successors[0]

            if best[0] > f_limit:
                return None, best[0], f_limit

            alternative = (
                successors[1][0]
                if len(successors) > 1
                else float('inf')
            )

            result_path, result_cost, new_f = recursive_best_first(
                best[1],
                best[2],
                best[3],
                min(f_limit, alternative)
            )

            best[0] = new_f

            if result_path is not None:
                return result_path, result_cost, f_limit

    return recursive_best_first(
        start,
        [start],
        0,
        float('inf')
    )


path, cost, _ = rbfs(
    graph,
    h,
    start,
    goal
)

print("Recursive Best First Search")
print("Path:", " -> ".join(path))
print("Cost:", cost)