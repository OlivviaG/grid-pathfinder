import random

# the code for creating the grid ! 

rows = 10
cols = 10

start = (0,0)
end = (9,9)

num_obstacles = 15

def make_obstacles(rows, cols, num_obstacles):
    obstacles = list()
    while len(obstacles) < num_obstacles:
        r = random.randint(0, rows - 1)
        c = random.randint(0, cols - 1)
        if (r, c) != start and (r, c) != end and (r, c) not in obstacles:
            obstacles.append((r, c))
    return obstacles

def create_grid(rows, cols):
    grid = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(0)
        grid.append(row)
    return grid

def place_obstacles(grid, obstacles):
    for (r, c) in obstacles:
        grid[r][c] = "#"
    grid[start[0]][start[1]] = "S"
    grid[end[0]][end[1]] = "E"
    return grid


def print_grid(grid):
    for row in grid:
        print(" ".join(str(cell) for cell in row))


if __name__ == "__main__":
    grid = create_grid(rows, cols)
    obstacles = make_obstacles(rows, cols, num_obstacles)
    grid = place_obstacles(grid, obstacles)
    print_grid(grid)
