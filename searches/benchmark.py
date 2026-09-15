# Barry Boyce Jr
# CPSC 447
# Fall 2026
# 9/14/2026
# project1
# benchmark.py

import csv
from parser import parse_maze
from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.ucs import ucs


# runs one search algorithm, returns nodes expanded, frontier size, cost
def run_test(algorithm, maze_data):
    if algorithm == "dfs":
        result = dfs(maze_data)
    elif algorithm == "bfs":
        result = bfs(maze_data)
    elif algorithm == "ucs":
        result = ucs(maze_data)

    total_cost = result["total_cost"]
    if total_cost is None:
        cost = "failed"
    else:
        cost = total_cost

    return result["nodes_expanded"], result["peak_frontier_size"], cost

# all combinations of test files
topologies = ["open", "corridor", "weighted"]
conditions = [(11, 7, 3), (21, 11, 3), (31, 17, 3), (41, 21, 3),
              (21, 11, 1), (21, 11, 2), (21, 11, 4), (21, 11, 5)]
algorithms = ["dfs", "bfs", "ucs"]

# loops through all test files & outputs results
with open("benchmark_results.csv", "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["maze_number", "algorithm", "topology", "width", "height", "num_goals",
                      "nodes_expanded", "max_frontier_size", "total_path_cost"])

    maze_number = 1
    for topology in topologies:
        for width, height, goals in conditions:
            path = f"testing/mazes/maze_{maze_number}.txt"
            maze_data = parse_maze(path)
            for algorithm in algorithms:
                nodes_expanded, peak_frontier_size, cost = run_test(algorithm, maze_data)
                writer.writerow([maze_number, algorithm, topology, width, height, goals,
                                  nodes_expanded, peak_frontier_size, cost])
                print(f"{algorithm} search for maze_{maze_number}.txt complete")     # progress
            maze_number += 1