
# the code for creating the grid ! 

rows = 10
cols = 10

def create_grid(rows, cols):
    grid = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(0)
        grid.append(row)
    return grid

def print_grid(grid):
    for row in grid:
        print(" ".join(str(cell) for cell in row))


if __name__ == "__main__":
    grid = create_grid(rows, cols)
    print_grid(grid)
