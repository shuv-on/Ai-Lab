import heapq
class p8_board:
 def __init__(self, board, x, y, depth, f):
 self.board = board
 self.x = x
 self.y = y
 self.depth = depth 
 self.f = f 
 def __lt__(self, other):
 return self.f < other.f
def heuristic(board):
 goal = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
 count = 0
 for i in range(3):
 for j in range(3):
 if board[i][j] != 0 and board[i][j] != goal[i][j]:
 count += 1
 return count
def a_star_search(start, x, y):
 pq = []
 h_start = heuristic(start)
 start_node = p8_board(start, x, y, 0, h_start)
 heapq.heappush(pq, start_node)
 visited = set()
 visited.add(tuple(map(tuple, start)))
 row = [0, 0, -1, 1]
 col = [-1, 1, 0, 0]
 while pq:
 current = heapq.heappop(pq)
 if heuristic(current.board) == 0:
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
 g_new = current.depth + 1
 h_new = heuristic(new_board)
 f_new = g_new + h_new
 heapq.heappush(pq, p8_board(new_board, new_x, new_y, g_new, f_new))
 print("No solution found")
# Example Run
start_board = [[1, 2, 3], [4, 5, 6], [7, 0, 8]]
a_star_search(start_board, 2, 1)
