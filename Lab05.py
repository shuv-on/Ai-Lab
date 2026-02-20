class Node:
 def __init__(self, board, parent=None, g=0, h=0):
 self.board = board
 self.parent = parent
 self.g = g # Cost from start
 self.h = h # Heuristic cost
 self.f = g + h # Total cost
def heuristic(board, goal):
 count = 0
 for i in range(3):
 for j in range(3):
 if board[i][j] != 0 and board[i][j] != goal[i][j]:
 count += 1
 return count
def get_neighbors(node, goal):
 neighbors = []
 # Find 0 (blank)
 x, y = -1, -1
 for i in range(3):
 for j in range(3):
 if node.board[i][j] == 0: x, y = i, j
 # Moves: Up, Down, Left, Right
 moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
 for dx, dy in moves:
 nx, ny = x + dx, y + dy
 if 0 <= nx < 3 and 0 <= ny < 3:
 new_board = [row[:] for row in node.board]
 new_board[x][y], new_board[nx][ny] = new_board[nx][ny], new_board[x][y]
 h_val = heuristic(new_board, goal)
 # Create new node
 new_node = Node(new_board, node, node.g + 1, h_val)
 neighbors.append(new_node)
 return neighbors
def ao_star(start_board, goal_board):
 # For 8-puzzle (OR-Graph nature), AO* behaves similarly to A* # but focuses on updating costs.
simpler implementation here:
 start_node = Node(start_board, None, 0, heuristic(start_board, goal_board))
 open_list = [start_node]
 closed_list = []
 while open_list:
 # Sort by lowest cost (f)
 open_list.sort(key=lambda x: x.f)
 current = open_list.pop(0)
 if current.board == goal_board:
 path = []
 while current:
 path.append(current.board)
 current = current.parent
 return path[::-1] # Return reversed path
 closed_list.append(current.board)
 # Expand
 neighbors = get_neighbors(current, goal_board)
 for neighbor in neighbors:
 if neighbor.board not in closed_list:
 open_list.append(neighbor)
 return None
# Execution
start = [[1, 2, 3], [4, 5, 0], [7, 8, 6]]
goal = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
path = ao_star(start, goal)
print(f"Solution found in {len(path)-1} moves.")

