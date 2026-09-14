# Barry Boyce Jr
# CPSC 447
# Fall 2026
# 9/13/2026
# project1
# bfs.py

from collections import deque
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

#carries out the breadth first search
def bfs(maze_data):
    all_goals = frozenset(maze_data["goals"])
    root = create_root(maze_data)

    closed = set()
    fringe = deque([root])
    fringe_states = {root.state}

    nodes_expanded = 0
    peak_frontier_size = 0

    #loops until the fringe is empty
    while fringe:
        peak_frontier_size = max(peak_frontier_size, len(fringe))

        node = fringe.popleft()
        fringe_states.discard(node.state)

        #if all goals found, returns dict of actions path, total cost, and metrics. 
        if all_goals_found(node.state, all_goals):
            return {
                "actions": node.get_path(),
                "nodes_expanded": nodes_expanded,
                "peak_frontier_size": peak_frontier_size,
                "total_cost": node.path_cost,
            }

        #makes sure nodes are closed
        if node.state not in closed:
            closed.add(node.state)
            nodes_expanded += 1

            #adds next possible moves to fringe
            children = expand(node, maze_data)
            for child in children:
                if child.state not in closed and child.state not in fringe_states:
                    fringe.append(child)
                    fringe_states.add(child.state)

    #search couldn't find all goals
    return {
        "actions": None,
        "nodes_expanded": nodes_expanded,
        "peak_frontier_size": peak_frontier_size,
        "total_cost": None,
    }