import heapq

# ---------------------- 1. 定义罗马尼亚地图邻接表 ----------------------
romania_map = {
    'Arad': [('Zerind', 75), ('Sibiu', 140), ('Timisoara', 118)],
    'Zerind': [('Arad', 75), ('Oradea', 71)],
    'Oradea': [('Zerind', 71), ('Sibiu', 151)],
    'Sibiu': [('Arad', 140), ('Oradea', 151), ('Fagaras', 99), ('Rimnicu Vilcea', 80)],
    'Timisoara': [('Arad', 118), ('Lugoj', 111)],
    'Lugoj': [('Timisoara', 111), ('Mehadia', 70)],
    'Mehadia': [('Lugoj', 70), ('Drobeta', 75)],
    'Drobeta': [('Mehadia', 75), ('Craiova', 120)],
    'Craiova': [('Drobeta', 120), ('Rimnicu Vilcea', 146), ('Pitesti', 138)],
    'Rimnicu Vilcea': [('Sibiu', 80), ('Craiova', 146), ('Pitesti', 97)],
    'Fagaras': [('Sibiu', 99), ('Bucharest', 211)],
    'Pitesti': [('Rimnicu Vilcea', 97), ('Craiova', 138), ('Bucharest', 101)],
    'Bucharest': [('Fagaras', 211), ('Pitesti', 101), ('Giurgiu', 90), ('Urziceni', 85)],
    'Giurgiu': [('Bucharest', 90)],
    'Urziceni': [('Bucharest', 85), ('Vaslui', 142), ('Hirsova', 98)],
    'Hirsova': [('Urziceni', 98), ('Eforie', 86)],
    'Eforie': [('Hirsova', 86)],
    'Vaslui': [('Iasi', 92), ('Urziceni', 142)],
    'Iasi': [('Vaslui', 92), ('Neamt', 87)],
    'Neamt': [('Iasi', 87)]
}

# ---------------------- 2. 定义启发函数（各城市到Bucharest直线距离） ----------------------
heuristic = {
    'Arad': 366, 'Bucharest': 0, 'Craiova': 160, 'Drobeta': 242,
    'Eforie': 161, 'Fagaras': 178, 'Giurgiu': 77, 'Hirsova': 151,
    'Iasi': 226, 'Lugoj': 244, 'Mehadia': 241, 'Neamt': 234,
    'Oradea': 380, 'Pitesti': 98, 'Rimnicu Vilcea': 193, 'Sibiu': 253,
    'Timisoara': 329, 'Urziceni': 80, 'Vaslui': 199, 'Zerind': 374
}

# ---------------------- 3. A*算法核心实现 ----------------------
def a_star_search(graph, start, goal, h):
    # 优先队列：(f(n)=g(n)+h(n), g(n), 当前节点, 路径)
    open_list = []
    heapq.heappush(open_list, (h[start], 0, start, [start]))
    visited = set()  # 已访问节点

    while open_list:
        f_cost, g_cost, current_node, path = heapq.heappop(open_list)

        # 找到目标节点，返回结果
        if current_node == goal:
            total_cost = g_cost
            return path, total_cost

        # 标记为已访问
        if current_node in visited:
            continue
        visited.add(current_node)

        # 遍历邻接节点
        for neighbor, edge_cost in graph[current_node]:
            if neighbor not in visited:
                new_g = g_cost + edge_cost  # 实际代价g(n)
                new_f = new_g + h[neighbor]  # 总代价f(n)
                new_path = path + [neighbor]  # 新路径
                heapq.heappush(open_list, (new_f, new_g, neighbor, new_path))

    # 无可达路径
    return None, float('inf')

# ---------------------- 4. 主函数：运行并打印结果 ----------------------
if __name__ == "__main__":
    start_city = 'Arad'
    goal_city = 'Bucharest'
    path, total_distance = a_star_search(romania_map, start_city, goal_city, heuristic)

    # 打印结果
    print("="*50)
    print(f"起点: {start_city} | 终点: {goal_city}")
    print("="*50)
    if path:
        print(f"✅ 最短路径: {' → '.join(path)}")
        print(f"✅ 总距离: {total_distance} km")
    else:
        print("❌ 未找到可达路径！")
    print("="*50)