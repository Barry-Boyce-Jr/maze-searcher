#generate_maze.cpp (created by Dr. Schwesinger) directly translated to generate_maze.py using Claude AI for testing

import sys
import random


def generate_maze(width, height, num_goals, weights, costs, loop_probability, gen):

    # Ensure odd dimensions for proper maze walls and consistent headers
    width = width if width % 2 != 0 else width + 1
    height = height if height % 2 != 0 else height + 1

    # Initialize grid with walls
    grid = [["#"] * width for _ in range(height)]

    base_dirs = [(0, -2), (0, 2), (-2, 0), (2, 0)]

    grid[1][1] = "."
    initial_dirs = base_dirs[:]
    gen.shuffle(initial_dirs)

    # StackElement equivalent: [x, y, dir_index, dirs]
    stack = []
    stack.append([1, 1, 0, initial_dirs])

    while stack:
        current = stack[-1]
        if current[2] >= 4:
            stack.pop()
            continue

        d = current[3][current[2]]
        current[2] += 1

        nx = current[0] + d[0]
        ny = current[1] + d[1]

        if nx > 0 and nx < width - 1 and ny > 0 and ny < height - 1 and grid[ny][nx] == "#":
            grid[current[1] + d[1] // 2][current[0] + d[0] // 2] = "."
            grid[ny][nx] = "."

            next_dirs = base_dirs[:]
            gen.shuffle(next_dirs)
            stack.append([nx, ny, 0, next_dirs])

    # Add loops by randomly removing a percentage of internal walls separating paths
    for y in range(1, height - 1):
        for x in range(1, width - 1):
            if grid[y][x] == "#":
                horiz = (grid[y][x-1] != "#" and grid[y][x+1] != "#")
                vert = (grid[y-1][x] != "#" and grid[y+1][x] != "#")
                if (horiz or vert) and gen.uniform(0.0, 1.0) < loop_probability:
                    grid[y][x] = "."

    path_cells = []
    for y in range(height):
        for x in range(width):
            if grid[y][x] == ".":
                path_cells.append((x, y))

    if len(path_cells) < num_goals + 1:
        raise RuntimeError("Maze too small for the requested number of goals.")

    def pop_random(vec):
        idx = gen.randrange(0, len(vec))
        p = vec[idx]
        vec[idx] = vec[-1]
        vec.pop()
        return p

    start = pop_random(path_cells)
    grid[start[1]][start[0]] = "S"

    for i in range(num_goals):
        g = pop_random(path_cells)
        grid[g[1]][g[0]] = "G"

    terrain_types = []
    terrain_weights = []
    for char in sorted(weights.keys()):
        terrain_types.append(char)
        terrain_weights.append(weights[char])

    for p in path_cells:
        chosen_idx = gen.choices(range(len(terrain_types)), weights=terrain_weights, k=1)[0]
        grid[p[1]][p[0]] = terrain_types[chosen_idx]

    result = ""
    result += "WIDTH: " + str(width) + "\n"
    result += "HEIGHT: " + str(height) + "\n"

    default_cost_names = {
        ".": "COST_DEFAULT",
        "M": "COST_MUD",
        "W": "COST_WATER",
    }

    for char in sorted(costs.keys()):
        cost_name = default_cost_names.get(char, "COST_" + char)
        result += cost_name + ": " + str(costs[char]) + "\n"

    for row in grid:
        result += "".join(row) + "\n"

    return result


def main():
    terrain_probs = {".": 0.8, "M": 0.1, "W": 0.1}
    terrain_costs = {".": 1, "M": 5, "W": 10}
    width, height, goals = 21, 11, 3
    loop_prob = 0.15

    try:
        if len(sys.argv) >= 4:
            width = int(sys.argv[1])
            height = int(sys.argv[2])
            goals = int(sys.argv[3])
    except ValueError as e:
        print(f"Error parsing command-line arguments: {e}", file=sys.stderr)
        print(f"Usage: {sys.argv[0]} [width] [height] [goals]", file=sys.stderr)
        sys.exit(1)

    gen = random.Random()

    try:
        print(generate_maze(width, height, goals, terrain_probs, terrain_costs, loop_prob, gen), end="")
    except RuntimeError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()