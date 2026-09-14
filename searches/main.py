# Barry Boyce Jr
# CPSC 447
# Fall 2026
# 9/8/2026
# project1
# main.py

import sys
from parser import parse_maze
from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.ucs import ucs
from pathlib import Path
import csv


#error if usage incorrect
if len(sys.argv) != 5:
    print("Usage: python main.py <dfs|bfs|ucs> <input_file> <output_file> <result_file>")
    sys.exit(1)

#saves cla
algorithm = sys.argv[1]
input_file = sys.argv[2]
output_file = sys.argv[3]
result_file = sys.argv[4]

#error for algorithm cla 
if algorithm != "dfs" and algorithm != "bfs" and algorithm != "ucs":
    print("algorithm must be 'dfs', 'bfs' or 'ucs'")
    sys.exit(1)

#parses maze 
maze_data = parse_maze(input_file)

#all searches
if algorithm == "bfs":
    result = bfs(maze_data)
elif algorithm == "dfs":
    result = dfs(maze_data)
elif algorithm == "ucs":
    result = ucs(maze_data)

#writes actions to output_file
with open(output_file, "w") as output:
    if result["actions"] is not None:
        for action in result["actions"]:
            output.write(action + "\n")

file_exists = Path(result_file).exists()

#writes to results file
with open(result_file, "a", newline="") as csvfile:
    writer = csv.writer(csvfile)
    if not file_exists:
        writer.writerow(["algorithm", "nodes_expanded", "max_frontier_size", "total_path_cost"])

    #if no solution cost is none
    if result["total_cost"] is not None:
        cost = result["total_cost"]
    else:
        cost = "failed"

    writer.writerow([algorithm, result["nodes_expanded"], result["peak_frontier_size"], cost])

#if no path found
if result["actions"] is None:
    print("No solution found", file=sys.stderr)
    sys.exit(1)