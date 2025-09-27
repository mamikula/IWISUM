class NGameSolver:
    def __init__(self, size):
        self.size = size
        self.pending_nodes = []
        self.processed_nodes = []

    def get_puzzle_input(self, message):
        print(message)
        return [input().split() for _ in range(self.size)]

    def compute_cost(self, current_node, target_board):
        return self.calculate_misplacements(current_node.board, target_board) + current_node.level

    def calculate_misplacements(self, board1, board2):
        return sum(
            board1[row][col] != board2[row][col] and board1[row][col] != '_'
            for row in range(self.size) for col in range(self.size)
        )

    def display(self, message, board=None):
        print(message)
        if board:
            for row in board:
                print(" ".join(row))
            print("")

    def solve_puzzle(self):
        initial_board = self.get_puzzle_input("Input the initial configuration:")
        target_board = self.get_puzzle_input("Input the target configuration:")

        start_node = BoardNode(initial_board, 0)
        start_node.cost = self.compute_cost(start_node, target_board)
        self.pending_nodes.append(start_node)

        self.display("\nExecuting A* Search\n")
        while self.pending_nodes:
            current = self.pending_nodes.pop(0)
            self.display("Current state:", current.board)

            if self.calculate_misplacements(current.board, target_board) == 0:
                self.display("Target configuration achieved!")
                return

            self.expand_node(current, target_board)

    def expand_node(self, node, target_board):
        for successor in node.generate_successors():
            successor.cost = self.compute_cost(successor, target_board)
            self.pending_nodes.append(successor)
        self.processed_nodes.append(node)
        self.pending_nodes.sort(key=lambda n: n.cost)


class BoardNode:
    def __init__(self, board, level):
        self.board = board
        self.level = level
        self.cost = 0

    def generate_successors(self):
        blank_x, blank_y = self._find_blank(self.board)
        moves = [
            (blank_x, blank_y - 1),
            (blank_x, blank_y + 1),
            (blank_x - 1, blank_y),
            (blank_x + 1, blank_y)
        ]
        return [BoardNode(self._swap_positions(self.board, blank_x, blank_y, nx, ny), self.level + 1)
                for nx, ny in moves if self._is_within_bounds(nx, ny)]

    def _find_blank(self, grid):
        for row_idx, row in enumerate(grid):
            for col_idx, item in enumerate(row):
                if item == '_':
                    return row_idx, col_idx

    def _swap_positions(self, grid, x1, y1, x2, y2):
        new_grid = [row[:] for row in grid]
        new_grid[x1][y1], new_grid[x2][y2] = new_grid[x2][y2], new_grid[x1][y1]
        return new_grid

    def _is_within_bounds(self, x, y):
        return 0 <= x < len(self.board) and 0 <= y < len(self.board)


if __name__ == "__main__":
    solver = NGameSolver(size=4)
    solver.solve_puzzle()

'''
Example Input:
1 2 4 _
5 6 3 8
9 10 7 15
12 13 11 14

1 2 3 4
5 6 7 8
9 10 11 _
12 13 14 15
'''
