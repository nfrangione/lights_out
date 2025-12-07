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
    """Non-verbose runner to find solution moves."""
    board_internal = 1 - np.array(initial_board_input, dtype=int) 
    Rows, N = board_internal.shape
    presses = np.zeros_like(board_internal, dtype=int)
    
    # 1. Apply guess for column 0
    for r in range(Rows):
        if (initial_col_0_press_pattern >> r) & 1:
            presses[r, 0] = 1
            apply_press_global(board_internal, r, 0, N)

    # 2. Chase the lights
    for col in range(N - 1):
        current_state_vector = board_internal[:, col]
        for r in range(Rows):
            if current_state_vector[r] == 1:
                presses[r, col + 1] = 1

        for r in range(Rows):
            if presses[r, col + 1]:
                apply_press_global(board_internal, r, col + 1, N)
        
    # 3. Check if solved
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
    """Detailed walkthrough of the solution."""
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
    """Main solver function."""
    for i in range(8):
        solution_moves = run_dfa_and_track_solution_internal(initial_board, i)
        if solution_moves:
            demonstrate_solution_step_by_step(initial_board, solution_moves)
            return
            
    print("\n\nFAILURE: Board is unsolvable for the 'All ON' goal.")

# ==========================================
# New Helper Functions for String Input
# ==========================================

def string_to_board(input_str):
    """
    Parses a string of 0s and 1s into a 3xN NumPy array.
    Returns the board if valid, or None if invalid.
    """
    # 1. Clean whitespace
    clean_str = input_str.strip()
    
    # 2. Validate characters (must be only 0 or 1)
    if not all(c in '01' for c in clean_str):
        return None
        
    # 3. Validate length (must be divisible by 3 and not empty)
    total_len = len(clean_str)
    if total_len == 0 or total_len % 3 != 0:
        return None
        
    # 4. Reshape into 3xN
    # We assume row-major order: first N chars are row 0, next N are row 1, etc.
    N = total_len // 3
    flat_array = np.array([int(c) for c in clean_str])
    board = flat_array.reshape(3, N)
    
    return board

def run_interactive_mode():
    """
    Continually prompts user for a string and runs the solver 
    until an invalid string is entered.
    """
    print("--- 3xN Lights Out Solver: Interactive Mode ---")
    print("Enter a string of 0s and 1s representing the board (row by row).")
    print("The length must be a multiple of 3 (e.g., a 3x3 board needs 9 characters).")
    print("Enter an invalid string (or 'exit') to stop.\n")

    while True:
        user_input = input(">> Enter board string: ")
        
        board = string_to_board(user_input)
        
        if board is None:
            print("Invalid input detected (Wrong length or non-binary characters). Exiting...")
            break
        
        print(f"Input accepted. Dimensions: 3 x {board.shape[1]}")
        solve_3xn_and_demonstrate(board)
        print("\n" + "-"*30 + "\n")

# Run the interactive loop
if __name__ == "__main__":
    run_interactive_mode()
