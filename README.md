Barry Boyce Jr
CPSC 447
Fall 2026
Project 1

REQUIREMENTS
    Python 3

HOW TO RUN
    1. navigate to searches directory `project1\searches`
    2. enter CLA `python main.py <dfs|bfs|ucs> testing/mazes/maze_1.txt output.txt results.csv`
        (this can be recreated with any file from testing/mazes dir)
        (results.csv will be appended each run, located in searches dir)
    3. enter CLA `python benchmark.py`
        (benchmark_results.csv will be recreated each run, located in searches dir)
        (this runs dfs, bfs, and ucs against all 24 test mazes in testing/mazes)


STATE-SPACE DESIGN
   The state was represented as (row, column, goals_visited) where goals_visited is a frozenset of all the coordinates
   of goals collected before and up until the current state. While different types of state representations would only require a tuple of (row, column), this assignment had the added challenge of having multiple goals, meaning the state would be different depending on whether or not you collected or didn't collect some goals. 
   a frozenset was chosen to ensure that duplicate states were not being expanded as this would be a waste of time. goals_visited being a frozenset allows the overall state tuple (row, col, goals_visited) to be stored in the explored set. Python requires anything stored in a set to be unchangeable, so a regular set is not allowed to be used inside another set unlike a frozenset.
   A sorted tuple could've also been used, since sorting removes the order problem tuples normally have (for example, both ((1,5),(6,2)) and ((6,2),(1,5)) would get sorted into the same order before being stored, so they'd compare equal). However, the cost would've been larger as sorted tuples need to be re-sorted every time a new goal is collected, adding extra work to every expansion. A frozenset avoids this entirely, since adding a goal is just goals_visited | {new_goal}, with no sorting step needed to guarantee two paths that collected the same goals in a different order are treated as equal.

SEARCH ANALYSIS

    Table 1. Open Topology — Nodes Expanded & Peak Frontier vs. Grid Size (k = 3 goals)
    | Maze # | Grid (W×H) | DFS Nodes | DFS Frontier | BFS Nodes | BFS Frontier | UCS Nodes | UCS Frontier |
    |--------|------------|-----------|--------------|-----------|--------------|-----------|--------------|
    | 1      | 11×7       | 56        | 20           | 150       | 19           | 150       | 22           |
    | 2      | 21×11      | 131       | 73           | 649       | 32           | 649       | 50           |
    | 3      | 31×17      | 407       | 147          | 516       | 80           | 516       | 110          |
    | 4      | 41×21      | 731       | 272          | 2,627     | 92           | 2,627     | 132          |

    Table 2. Corridor Topology — Nodes Expanded & Peak Frontier vs. Grid Size (k = 3 goals)
    | Maze # | Grid (W×H) | DFS Nodes | DFS Frontier | BFS Nodes | BFS Frontier | UCS Nodes | UCS Frontier |
    |--------|------------|-----------|--------------|-----------|--------------|-----------|--------------|
    | 9      | 11×7       | 70        | 9            | 144       | 9            | 144       | 10           |
    | 10     | 21×11      | 182       | 5            | 213       | 9            | 213       | 9            |
    | 11     | 31×17      | 302       | 18           | 549       | 13           | 549       | 13           |
    | 12     | 41×21      | 425       | 15           | 568       | 11           | 568       | 12           |

    Table 3. Weighted Topology — Nodes Expanded & Peak Frontier vs. Grid Size (k = 3 goals)
    | Maze # | Grid (W×H) | DFS Nodes | DFS Frontier | BFS Nodes | BFS Frontier | UCS Nodes | UCS Frontier |
    |--------|------------|-----------|--------------|-----------|--------------|-----------|--------------|
    | 17     | 11×7       | 55        | 6            | 56        | 5            | 53        | 5            |
    | 18     | 21×11      | 88        | 14           | 330       | 19           | 359       | 20           |
    | 19     | 31×17      | 458       | 62           | 972       | 36           | 1,042     | 60           |
    | 20     | 41×21      | 357       | 59           | 1,816     | 66           | 1,951     | 93           |

    Table 4. Open Topology — Nodes Expanded & Peak Frontier vs. Goal Count (21×11 grid)
    | Maze # | Goals (k) | DFS Nodes | DFS Frontier | BFS Nodes | BFS Frontier | UCS Nodes | UCS Frontier |
    |--------|-----------|-----------|--------------|-----------|--------------|-----------|--------------|
    | 5      | 1         | 37        | 18           | 22        | 7            | 22        | 10           |
    | 6      | 2         | 86        | 39           | 195       | 21           | 195       | 31           |
    | 2      | 3         | 131       | 73           | 649       | 32           | 649       | 50           |
    | 7      | 4         | 190       | 101          | 1,241     | 118          | 1,241     | 179          |
    | 8      | 5         | 296       | 92           | 2,848     | 154          | 2,848     | 200          |

    Table 5. Corridor Topology — Nodes Expanded & Peak Frontier vs. Goal Count (21×11 grid)
    | Maze # | Goals (k) | DFS Nodes | DFS Frontier | BFS Nodes | BFS Frontier | UCS Nodes | UCS Frontier |
    |--------|-----------|-----------|--------------|-----------|--------------|-----------|--------------|
    | 13     | 1         | 22        | 6            | 12        | 2            | 12        | 2            |
    | 14     | 2         | 48        | 6            | 78        | 6            | 78        | 6            |
    | 10     | 3         | 182       | 5            | 213       | 9            | 213       | 9            |
    | 15     | 4         | 153       | 9            | 198       | 12           | 198       | 13           |
    | 16     | 5         | 102       | 10           | 492       | 15           | 492       | 16           |

    Table 6. Weighted Topology — Nodes Expanded & Peak Frontier vs. Goal Count (21×11 grid)
    | Maze # | Goals (k) | DFS Nodes | DFS Frontier | BFS Nodes | BFS Frontier | UCS Nodes | UCS Frontier |
    |--------|-----------|-----------|--------------|-----------|--------------|-----------|--------------|
    | 21     | 1         | 44        | 8            | 55        | 7            | 35        | 9            |
    | 22     | 2         | 105       | 13           | 48        | 5            | 40        | 5            |
    | 18     | 3         | 88        | 14           | 330       | 19           | 359       | 20           |
    | 23     | 4         | 170       | 26           | 786       | 40           | 848       | 57           |
    | 24     | 5         | 281       | 27           | 1,158     | 48           | 1,177     | 67           |

From Table 1, Table 2, Table 4, and Table 5 we can see that BFS and UCS produce the exact same nodes expanded,
and total path cost on every single open and corridor maze. This matches the theoretical
relationship between the two algorithms, since COST_DEFAULT is the only cost defined in those two topologies,
so every step costs the same and UCS's priority queue ends up behaving exactly like a plain FIFO queue, which
is what BFS already is. However, Table 3 and Table 6, which cover the weighted topology, show BFS and UCS no longer matching on nodes expanded (Table 3, maze 20, 41×21: BFS expands 1,816 nodes vs. UCS's 1,951), since the priority queue in a weighted maze is actually being driven by real cost differences from the mud and water terrain instead of collapsing down into FIFO order.

Table 4, Table 5, and Table 6 also show how much the state space grows as the goal count increases, even
though the grid size in all three of these tables stays fixed at 21×11. This is most noticeable in Table 4,
where BFS goes from only 22 nodes expanded at k=1 (maze 5) all the way up to 2,848 nodes expanded at k=5
(maze 8), which is around 130x more work for only 5x more goals. This matches the state-space design covered
above, since each extra goal roughly doubles the number of goal-subset versions of every cell the search has
to consider, so nodes expanded grows far faster than linear as k increases.

It is clear from benchmark_results.csv, which is generated from the CLA `python benchmark.py`, that UCS's
peak frontier size is never smaller than BFS's, even in Table 1, Table 2, Table 4, and Table 5 where nodes
expanded is exactly the same for both. As shown in Table 1, maze 2 (21×11), BFS and UCS both expand 649
nodes, but BFS's peak frontier only reaches 32 while UCS's reaches 50. This is not a difference in the
algorithms themselves, it is because UCS only checks the closed set once a node is popped off the heap, so
duplicate copies of the same state can sit in the frontier at the same time, while BFS actively blocks a
state from being added to the frontier a second time. One notable outlier in the weighted data is Table 6,
maze 22 (k=2), where DFS actually expands more nodes than BFS (105 vs. 48). this is most likely because the
weighted terrain in that specific maze happens to push BFS toward the goals along a much shorter route than
DFS finds on its first pass.

Table 1 and Table 2 also show that DFS's peak frontier behaves completely differently depending on the
topology. Table 2, maze 12 (corridor, 41×21), shows DFS's frontier staying small across every grid size, only
reaching 15. However, Table 1, maze 4 (open, 41×21), shows DFS's frontier reaching 272, which is larger than
both BFS's 92 and UCS's 132 on that exact same maze. This is because an open, well-connected maze lets DFS
reach the same physical cell under several different goal-subsets along different branches before it
finishes exploring any of them, so the stack builds up to far more than one path's worth of entries. A
corridor maze does not give DFS this option, since there usually isn't more than one route between goals,
which keeps the frontier close to the O(b·m) bound instead.

OPTIMALITY EVALUATION
    Table 7. Weighted Topology — Total Path Cost (DFS vs. BFS vs. UCS)
    | Maze # | Grid × Goals | DFS Cost | BFS Cost | UCS Cost |
    |--------|--------------|----------|----------|----------|
    | 17     | 11×7, k=3    | 48       | 54       | 48       |
    | 18     | 21×11, k=3   | 120      | 85       | 85       |
    | 19     | 31×17, k=3   | 447      | 99       | 94       |
    | 20     | 41×21, k=3   | 654      | 120      | 115      |
    | 21     | 21×11, k=1   | 50       | 16       | 16       |
    | 22     | 21×11, k=2   | 13       | 13       | 13       |
    | 23     | 21×11, k=4   | 196      | 143      | 122      |
    | 24     | 21×11, k=5   | 131      | 103      | 103      |

Table 7 shows that UCS's total path cost is never higher than BFS's on any of the 8 weighted mazes, and is
lower in 4 of them (mazes 17, 19, 20, and 23). This is what UCS's optimality guarantee predicts as it will always find the cheapest path to the goal, since it is the only one of the three algorithms that actually accounts for terrain cost while deciding which node to expand next. BFS ties UCS whenever the shallowest path to all the goals also happens
to be the cheapest one, but BFS has no way of noticing when a path with more steps would actually end up cheaper
overall. Maze 19 shows this. BFS picks a path that ends up costing 99, while UCS finds a path that only
costs 94, even though it takes a few more steps to get there. DFS doesn't pay attention to cost at all, it
just stops as soon as it finds any path that reaches all the goals, good or bad. This shows up in Table 7
too, where DFS's path in maze 20 ends up costing 654, compared to the cheapest possible path, which only
costs 115. The only two mazes where DFS happens to land on the cheapest path anyway are maze 17 and maze 22.