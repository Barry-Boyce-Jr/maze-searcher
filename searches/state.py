# Barry Boyce Jr
# CPSC 447
# Fall 2026
# 9/11/2026
# project1
# state.py

#search tree node
class Node:

    #node constructor
    def __init__(self, state, parent=None, action=None, path_cost=0, depth=0):
        self.state = state
        self.parent = parent
        self.action = action
        self.path_cost = path_cost
        self.depth = depth

    #creates list of actions for final output
    def get_path(self):
        actions = []
        node = self

        while node.parent is not None:
            actions.append(node.action)
            node = node.parent

        actions.reverse()
        return actions

#determines if position is within the maze   
def  in_bounds(row, column, height, width):
    return 0 <= row < height and 0 <= column < width

#creates child nodes of possible moves,
#checks if possible move would retrieve a goal
#adds to list of child nodes.
def expand(node, maze_data):
    #info about maze
    maze = maze_data["maze"]
    costs = maze_data["costs"]
    goals = maze_data["goals"]
    height = maze_data["height"]
    width = maze_data["width"]

    row = node.state[0]
    column = node.state[1]
    goals_visited = node.state[2]

    #direction, move row, move column
    directions = [
        ("north", -1, 0),
        ("south", 1, 0),
        ("east", 0, 1),
        ("west", 0, -1),
    ]

    # searches through possible moves
    children = []
    for direction in directions:
        action = direction[0]
        row_move = direction[1]
        column_move = direction[2]

        new_row = row + row_move
        new_column = column + column_move

        if not in_bounds(new_row, new_column, height, width):
            continue

        new_terrain = maze[new_row][new_column]

        if new_terrain == "#":
            continue

        new_step_cost = costs[new_terrain]
        new_goals_visited = goals_visited

        #stores if a new goal is visited
        if (new_row, new_column) in goals and (new_row, new_column) not in goals_visited:
            new_goals_visited = goals_visited | {(new_row, new_column)}

        #updates state
        new_state = (new_row, new_column, new_goals_visited)   

        #creates new child node
        child = Node(
            state=new_state,
            parent=node,
            action=action,
            path_cost=node.path_cost + new_step_cost,
            depth=node.depth + 1,
        )

        #adds child node to list of possible moves
        children.append(child)

    #returns list of possible moves
    return children

    



