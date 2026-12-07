import os
import pandas as pd
from collections import deque


def build_tourism_graph(data_frame, province="Bali", limit=8):
    """Membangun grafik keterhubungan tempat wisata berdasarkan provinsi."""
    sub_df = data_frame[data_frame['provinsi'] == province].dropna(subset=['nama_wisata'])
    places = sub_df['nama_wisata'].unique()[:limit].tolist()
    graph = {p: [] for p in places}

    # Hubungkan destinasi secara terurut
    for i in range(len(places) - 1):
        graph[places[i]].append(places[i + 1])
        graph[places[i + 1]].append(places[i])

    # Tambahkan jalur alternatif untuk simulasi grafik bercabang
    if len(places) >= 4:
        graph[places[0]].append(places[3])
        graph[places[3]].append(places[0])

    return graph, places


def bfs_search(graph, start, goal):
    """Implementasi Agen Pencari Breadth-First Search (BFS)."""
    visited = set()
    queue = deque([[start]])

    while queue:
        path = queue.popleft()
        node = path[-1]
        if node == goal:
            return path
        if node not in visited:
            visited.add(node)
            for neighbor in graph.get(node, []):
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)
    return None


def dfs_search(graph, start, goal):
    """Implementasi Agen Pencari Depth-First Search (DFS)."""
    visited = set()
    stack = [[start]]

    while stack:
        path = stack.pop()
        node = path[-1]
        if node == goal:
            return path
        if node not in visited:
            visited.add(node)
            for neighbor in graph.get(node, []):
                new_path = list(path)
                new_path.append(neighbor)
                stack.append(new_path)
    return None


def run_searching_agent_demo(csv_path='wisata_nusantara.csv'):
    print("=== DEMO SEARCHING AGENT (BFS & DFS) ===")
    if not os.path.exists(csv_path):
        print(f"Error: File '{csv_path}' tidak ditemukan. Silakan unduh dataset terlebih dahulu.")
        return

    df = pd.read_csv(csv_path)
    graph, places = build_tourism_graph(df, province="Bali", limit=8)

    if len(places) < 4:
        print("Data tempat wisata tidak mencukupi untuk simulasi graf.")
        return

    start_node = places[0]
    goal_node = places[3]

    print(f"Start: {start_node} | Goal: {goal_node}")
    print("Hasil Rute BFS:", bfs_search(graph, start_node, goal_node))
    print("Hasil Rute DFS:", dfs_search(graph, start_node, goal_node))


if __name__ == '__main__':
    run_searching_agent_demo()
