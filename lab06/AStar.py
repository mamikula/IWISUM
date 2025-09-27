class NPuzzleSolver:
    def __init__(self, dimension):
        self.dimension = dimension
        self.open_list = []
        self.closed_list = []

    def get_input(self):
        puzzle = []
        for _ in range(self.dimension):
            row = input().split()
            puzzle.append(row)
        return puzzle

    def calculate_cost(self, start, goal):
        """f(x) = h(x) + g(x)."""
        return self.misplaced_tiles(start.state, goal) + start.depth

    def misplaced_tiles(self, start, goal):
        return sum(1 for i in range(self.dimension) for j in range(self.dimension)
                   if start[i][j] != goal[i][j] and start[i][j] != '_')

    def print_state(self, state):
        print("Current state:")
        for row in state:
            print(" ".join(row))
        print("")

    def solve(self):
        print("Enter start matrix:")
        start_state = self.get_input()
        print("Enter goal matrix:")
        goal_state = self.get_input()

        start_node = PuzzleNode(start_state, 0, 0)
        start_node.cost = self.calculate_cost(start_node, goal_state)
        self.open_list.append(start_node)

        print("\nAlgorithm started\n")
        while self.open_list:
            current_node = self.open_list.pop(0)

            self.print_state(current_node.state)

            if self.misplaced_tiles(current_node.state, goal_state) == 0:
                print("Goal matrix reached")
                return

            children = current_node.create_children()
            for child in children:
                child.cost = self.calculate_cost(child, goal_state)
                self.open_list.append(child)

            self.closed_list.append(current_node)
            self.open_list.sort(key=lambda x: x.cost)


class PuzzleNode:
    def __init__(self, state, depth, cost):
        self.state = state
        self.depth = depth
        self.cost = cost

    def create_children(self):
        x, y = self.locate(self.state, '_')
        moves = [
            [x, y - 1],
            [x, y + 1],
            [x - 1, y],
            [x + 1, y]
        ]
        children = []

        for move in moves:
            new_state = self.swap(self.state, x, y, move[0], move[1])
            if new_state is not None:
                child_node = PuzzleNode(new_state, self.depth + 1, 0)
                children.append(child_node)

        return children

    def swap(self, puzzle, x1, y1, x2, y2):
        if 0 <= x2 < len(self.state) and 0 <= y2 < len(self.state):
            temp_puzzle = [row[:] for row in puzzle]
            temp_puzzle[x1][y1], temp_puzzle[x2][y2] = temp_puzzle[x2][y2], temp_puzzle[x1][y1]
            return temp_puzzle
        return None

    def locate(self, puzzle, value):
        for i, row in enumerate(puzzle):
            for j, element in enumerate(row):
                if element == value:
                    return i, j


if __name__ == "__main__":
    puzzle_dimension = 4
    solver = NPuzzleSolver(puzzle_dimension)
    solver.solve()

'''
1 2 4 _
5 6 3 8
9 10 7 15
12 13 11 14

1 2 3 4
5 6 7 8
9 10 11 _
12 13 14 15
'''
