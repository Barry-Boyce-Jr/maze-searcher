# Barry Boyce Jr
# CPSC 447
# Fall 2026
# 9/13/2026
# project1
# ucs.py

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

def ucs(maze_data):
    pass