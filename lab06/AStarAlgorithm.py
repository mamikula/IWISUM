class Node:
    def __init__(self, data, level, fval):
        """Initialize the node with the data, level of the node, and calculated f-value."""
        self.data = data
        self.level = level
        self.fval = fval

    def generate_child(self):
        """Generate child nodes by moving the blank space in four directions: up, down, left, right."""
        x, y = self.find(self.data, '_')
        possible_moves = [[x, y - 1], [x, y + 1], [x - 1, y], [x + 1, y]]
        children = []

        for i in possible_moves:
            child_data = self.shuffle(self.data, x, y, i[0], i[1])
            if child_data is not None:
                child_node = Node(child_data, self.level + 1, 0)
                children.append(child_node)

        return children

    def shuffle(self, puz, x1, y1, x2, y2):
        """Move the blank space in the given direction, return None if out of bounds."""
        if 0 <= x2 < len(self.data) and 0 <= y2 < len(self.data):
            temp_puz = self.copy(puz)
            temp_puz[x1][y1], temp_puz[x2][y2] = temp_puz[x2][y2], temp_puz[x1][y1]
            return temp_puz
        return None

    def copy(self, root):
        """Create a copy of the given matrix."""
        return [row[:] for row in root]

    def find(self, puz, val):
        """Find the position of the given value (e.g., blank space)."""
        for i, row in enumerate(puz):
            for j, element in enumerate(row):
                if element == val:
                    return i, j


class Puzzle:
    def __init__(self, size):
        """Initialize puzzle size, open list, and closed list."""
        self.n = size
        self.open = []
        self.closed = []

    def accept(self):
        """Accept puzzle input from the user."""
        print(f"Enter the puzzle state row by row (use '_' for blank space):")
        puz = []
        for i in range(self.n):
            temp = input().split()
            puz.append(temp)
        return puz

    def f(self, start, goal):
        """Heuristic Function: f(x) = h(x) + g(x)."""
        return self.heuristic(start.data, goal) + start.level

    def heuristic(self, start, goal):
        """Calculate the heuristic: number of misplaced tiles."""
        return sum(1 for i in range(self.n) for j in range(self.n)
                   if start[i][j] != goal[i][j] and start[i][j] != '_')

    def process(self):
        """Solve the puzzle using A* algorithm."""
        print("Enter the start state matrix:")
        start_state = self.accept()
        print("Enter the goal state matrix:")
        goal_state = self.accept()

        start_node = Node(start_state, 0, 0)
        start_node.fval = self.f(start_node, goal_state)
        self.open.append(start_node)

        print("\nSolving the puzzle...\n")
        while self.open:
            # Pick the node with the smallest f-value
            current_node = self.open.pop(0)

            # Print the current state
            print("Current state:")
            for row in current_node.data:
                print(" ".join(row))
            print("")

            # Check if the goal state is reached
            if self.heuristic(current_node.data, goal_state) == 0:
                print("Goal state reached!")
                return

            # Generate children and calculate their f-values
            children = current_node.generate_child()
            for child in children:
                child.fval = self.f(child, goal_state)
                self.open.append(child)

            # Add the current node to the closed list
            self.closed.append(current_node)

            # Sort the open list by f-value
            self.open.sort(key=lambda x: x.fval)


# Run the Puzzle Solver
if __name__ == "__main__":
    puzzle_size = 4  # For a 3x3 puzzle
    puzzle = Puzzle(puzzle_size)
    puzzle.process()

# 1 2 3
# _ 4 6
# 7 5 8

# 1 2 3
# 4 5 6
# 7 8 _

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