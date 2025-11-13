import heapq

def dijkstra(n, edges, src, dest):
    # Step 1: Create adjacency list
    graph = {i: [] for i in range(1, n+1)}
    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))  # undirected graph
    
    # Step 2: Initialize data structures
    dist = {i: float('inf') for i in range(1, n+1)}
    parent = {i: None for i in range(1, n+1)}
    dist[src] = 0
    
    # Step 3: Priority queue (min-heap)
    pq = [(0, src)]  # (distance, node)
    
    while pq:
        curr_dist, node = heapq.heappop(pq)
        
        # Skip if already found a shorter path
        if curr_dist > dist[node]:
            continue
        
        # Explore neighbors
        for neighbor, weight in graph[node]:
            new_dist = curr_dist + weight
            
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                parent[neighbor] = node
                heapq.heappush(pq, (new_dist, neighbor))
    
    # Step 4: Reconstruct path
    path = []
    node = dest
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()
    
    # Step 5: Output
    if dist[dest] == float('inf'):
        print("No path exists between", src, "and", dest)
    else:
        print("Shortest Path:", " -> ".join(map(str, path)))
        print("Total Distance:", dist[dest])


# Example Run
n = 5
m = 6
edges = [
    (1, 2, 2),
    (1, 3, 4),
    (2, 3, 1),
    (2, 4, 7),
    (3, 5, 3),
    (4, 5, 1)
]
src, dest = 1, 5

dijkstra(n, edges, src, dest)
