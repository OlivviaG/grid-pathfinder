
# the code for creating the grid ! 

rows = 10
cols = 10

start = (0,0)
end = (9,9)
obstacles = [(2,3), (3,3), (4,3), (5,3), (5,4), (6,6)]

def create_grid(rows, cols):
    grid = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(0)
        grid.append(row)
    return grid

def place_obstacles(grid):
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
    grid = place_obstacles(grid)
    print_grid(grid)
