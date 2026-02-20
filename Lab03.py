import heapq
class p8_board:
 def __init__(self, board, x, y, depth, h):
 self.board = board
 self.x = x
 self.y = y
 self.depth = depth
 self.h = h
 def __lt__(self, other):
 return self.h < other.h
def heuristic(board):
 goal = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
 count = 0
 for i in range(3):
 for j in range(3):
 if board[i][j] != 0 and board[i][j] != goal[i][j]:
 count += 1
 return count
def best_first_search(start, x, y):
 pq = []
 initial_h = heuristic(start)
 start_node = p8_board(start, x, y, 0, initial_h)
 heapq.heappush(pq, start_node)
 visited = set()
 visited.add(tuple(map(tuple, start)))
 row = [0, 0, -1, 1]
 col = [-1, 1, 0, 0]
 while pq:
 current = heapq.heappop(pq)
 if current.h == 0:
 print(f"Solution found at depth {current.depth}")
 return
 for i in range(4):
 new_x = current.x + row[i]
 new_y = current.y + col[i]
 if 0 <= new_x < 3 and 0 <= new_y < 3:
 new_board = [r[:] for r in current.board]
 new_board[current.x][current.y], new_board[new_x][new_y] = \
 new_board[new_x][new_y], new_board[current.x][current.y]
 board_tuple = tuple(map(tuple, new_board))
 if board_tuple not in visited:
 visited.add(board_tuple)
 h_val = heuristic(new_board)
 heapq.heappush(pq, p8_board(new_board, new_x, new_y, current.depth + 1,
h_val))
 print("No solution found")
# Example Run
start_board = [[1, 2, 3], [4, 5, 6], [7, 0, 8]]
best_first_search(start_board, 2, 1)
