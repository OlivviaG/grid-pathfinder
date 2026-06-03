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

from collections import deque

def reconstruct_path(came_from, current):
    total_path = [current]
    while current in came_from:
        current = came_from[current]
        total_path.append(current)
    return total_path[::-1]  # reverse the path to get it from start to end

def get_neighbors(position, rows, cols):
    r, c = position
    neighbors = [(r-1, c), (r+1, c), (r, c-1), (r, c+1)]
    return [(r, c) for (r, c) in neighbors if 0 <= r < rows and 0 <= c < cols]

def BFS(grid, start, end): 
    queue = deque([start])
    visited = set()
    came_from = {}
    
    while queue:
        current = queue.popleft()
        if current == end:
            return reconstruct_path(came_from, end)
        
        visited.add(current)
        
        for neighbor in get_neighbors(current, rows, cols):
            if neighbor not in visited and grid[neighbor[0]][neighbor[1]] != "#":
                queue.append(neighbor)
                visited.add(neighbor)
                # keep track of how we got to this neighbor for path reconstruction
                came_from[neighbor] = current


path = BFS(grid, start, end)
if path:
    print(f"\nPath found! Length: {len(path)}")
    print(path)
else:
    print("No path found!")