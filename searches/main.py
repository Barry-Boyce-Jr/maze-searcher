# Barry Boyce Jr
# CPSC 447
# Fall 2026
# 9/8/2026
# project1
# main.py

import sys
import csv
import heapq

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