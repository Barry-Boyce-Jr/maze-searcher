# Barry Boyce Jr
# CPSC 447
# Fall 2026
# 9/10/2026
# project1
# parser.py

HEADERS = {
    "WIDTH",
    "HEIGHT", 
    "COST_DEFAULT", 
    "COST_MUD", 
    "COST_WATER"
    }

#parses through mazes & headers
#returns dict of maze data
def parse_maze(input):

    #initialize maze data
    width = None
    height = None
    cost_default = None
    cost_mud = None
    cost_water = None
    maze_lines = []

    with open(input, "r") as file:
        for line in file:
            if not line.strip():
                continue

            line = line.rstrip("\n")
            tuple_data = line.split(":")
            header = tuple_data[0].strip()

            if header in HEADERS:  
                value = int(tuple_data[1])

                if header == "WIDTH":
                    width = value
                elif header == "HEIGHT":
                    height = value
                elif header == "COST_DEFAULT":
                    cost_default = value
                elif header == "COST_MUD":
                    cost_mud = value
                elif header == "COST_WATER":
                    cost_water = value

            else:
                maze_lines.append(line)

    #sets costs of maze characters
    costs = {
        ".": cost_default,
        "S": cost_default,
        "G": cost_default,
        "M": cost_mud,
        "W": cost_water,
        "#": None

    }

    #determines coordinates of maze data
    start = None
    goals = []
    for row_num, row in enumerate(maze_lines):
        for column_num, character in enumerate(row):
            if character == "S":
                start = (row_num, column_num)
            if character == "G":
                goals.append((row_num, column_num))

    return {
        "maze": maze_lines,
        "width": width,
        "height": height,
        "costs": costs,
        "start": start,
        "goals": goals,
    }
