# Barry Boyce Jr
# CPSC 447
# Fall 2026
# 9/13/2026
# project1
# ucs.py

import heapq
from state import Node, expand

#checks whether every goal is visited
def all_goals_found(state, all_goals):
    goals_visited = state[2]
    return goals_visited == all_goals

#creates root node
def create_root(maze_data):
    row, column = maze_data["start"]
    start_state = (row, column, frozenset())
    return Node(state=start_state, parent=None, action=None, path_cost=0, depth=0)

#carries out the uninformed cost search
def ucs(maze_data):
    all_goals = frozenset(maze_data["goals"])
    root = create_root(maze_data)

    closed = set()
    tie_break = 0
    fringe = [(0, tie_break, root)]
    nodes_expanded = 0
    peak_frontier_size = 0

    #loops until the fringe is empty
    while fringe:
        peak_frontier_size = max(peak_frontier_size, len(fringe))
        popped_entry = heapq.heappop(fringe)
        cost = popped_entry[0]
        node = popped_entry[2]

        if node.state in closed:
            continue

        #if all goals found, returns dict of actions path, total cost, and metrics.
        if all_goals_found(node.state, all_goals):
            return {
                "actions": node.get_path(),
                "nodes_expanded": nodes_expanded,
                "peak_frontier_size": peak_frontier_size,
                "total_cost": node.path_cost,
            }

        #makes sure nodes are closed
        closed.add(node.state)
        nodes_expanded += 1

        #adds next possible moves to fringe, ordered by path cost
        children = expand(node, maze_data)
        for child in children:
            if child.state not in closed:
                tie_break += 1
                new_entry = (child.path_cost, tie_break, child)
                heapq.heappush(fringe, new_entry)

    #search couldn't find all goals
    return {
        "actions": None,
        "nodes_expanded": nodes_expanded,
        "peak_frontier_size": peak_frontier_size,
        "total_cost": None,
    }