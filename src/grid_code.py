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




# now onto the pathfinding algorithm !

# start at S 
# look at neighbors (up, down, left, right)
# if neighbour isn't wall or visited, add it to the queue 
# keep track of how you got to each cell so you can reconstruct the path at the end
# if neighbour is E, stop and reconstruct the path

from collection import deque

def BFS(grid, start, end): 
    queue = deque([start])
    visited = set()
    came_from = {}
    
    while queue != 0:
        current = queue.popleft()
        if current == end:
            return reconstruct_path(current)
        
        visited.add(current)
        
        for neighbor in get_neighbors(current):
            if neighbor not in visited and grid[neighbor[0]][neighbor[1]] != "#":
                queue.append(neighbor)
                visited.add(neighbor)
                # keep track of how we got to this neighbor for path reconstruction
                came_from[neighbor] = current