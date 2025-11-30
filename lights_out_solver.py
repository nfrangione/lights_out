import numpy as np

def print_board(board, step_description):
    """Helper to print the current state of the board clearly."""
    print(f"\n--- Step: {step_description} ---")
    for row in board:
        print(" ".join(map(str, row)))
    print("---------------------------------")

def apply_press_global(board_state, row, col, N_val):
    """Helper to apply a single button press effect in GF(2) with bounds checking."""
    def toggle(r_t, c_t):
        if 0 <= r_t < 3 and 0 <= c_t < N_val:
            board_state[r_t, c_t] = 1 - board_state[r_t, c_t]

    toggle(row, col)
    toggle(row - 1, col)
    toggle(row + 1, col)
    toggle(row, col - 1)
    toggle(row, col + 1)

def run_dfa_and_track_solution_internal(initial_board_input, initial_col_0_press_pattern):
    """Non-verbose version of the runner just to get the solution moves list."""
    board_internal = 1 - np.array(initial_board_input, dtype=int) 
    Rows, N = board_internal.shape
    presses = np.zeros_like(board_internal, dtype=int)
    
    for r in range(Rows):
        if (initial_col_0_press_pattern >> r) & 1:
            presses[r, 0] = 1
            apply_press_global(board_internal, r, 0, N)

    for col in range(N - 1):
        current_state_vector = board_internal[:, col]
        for r in range(Rows):
            if current_state_vector[r] == 1:
                presses[r, col + 1] = 1

        for r in range(Rows):
            if presses[r, col + 1]:
                apply_press_global(board_internal, r, col + 1, N)
        
    if np.sum(board_internal) == 0:
        solution_moves = []
        for r in range(Rows):
            for c in range(N):
                if presses[r, c]:
                    solution_moves.append((r, c))
        return solution_moves
    else:
        return None


def demonstrate_solution_step_by_step(initial_board, solution_moves):
    """
    Takes the initial board and the list of solution moves, and prints
    the board state after each individual button click.
    """
    board = np.array(initial_board, dtype=int)
    _, N = board.shape
    
    print("\n\n" + "="*50)
    print(f"DEMONSTRATING SOLUTION STEP-BY-STEP ({len(solution_moves)} moves)")
    print("="*50)
    print_board(board, "Starting Board")
    
    for move_index, (row, col) in enumerate(solution_moves):
        apply_press_global(board, row, col, N)
        print_board(board, f"After clicking button ({row}, {col}) (Move {move_index + 1}/{len(solution_moves)})")
        
    print("\n*** Demonstration Complete *** The board is now all ON (1s).")


def solve_3xn_and_demonstrate(initial_board):
    """
    Main function to find the solution and then demonstrate it step-by-step.
    """
    solution_moves = None
    for i in range(8):
        solution_moves = run_dfa_and_track_solution_internal(initial_board, i)
        if solution_moves:
            # Solution found, now demonstrate it
            demonstrate_solution_step_by_step(initial_board, solution_moves)
            return solution_moves
            
    print("\n\nFAILURE: Board is unsolvable for the 'All ON' goal.")
    return None

# Example Usage:
# The board 101, 010, 101 which IS solvable to all 1s
board_3x3_solvable = np.array([
   [0, 1, 0, 0, 1, 0, 0, 0, 0, 0], 
   [0, 0, 1, 0, 0, 1, 0, 0, 0, 0],
   [0, 0, 0, 1, 0, 0, 1, 0, 0, 0]
])

# Run the solver and demonstration
solve_3xn_and_demonstrate(board_3x3_solvable)