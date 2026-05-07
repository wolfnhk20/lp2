import tkinter as tk

N = 4 

solutions = []
current_solution = 0

def is_safe(board, row, col):
    for i in range(row):
        if board[i] == col or \
           abs(board[i] - col) == abs(i - row):
            return False
    return True

def solve(board, row):
    if row == N:
        solutions.append(board[:])
        return
    for col in range(N):
        if is_safe(board, row, col):
            board[row] = col
            solve(board, row + 1)
            board[row] = -1

def draw_board(solution):
    for i in range(N):
        for j in range(N):
            if solution[i] == j:
                labels[i][j].config(text="👑", bg="#cfe2f3")
            else:
                labels[i][j].config(text="", bg="white")

def show_solution():
    global current_solution
    if solutions:
        draw_board(solutions[current_solution])
        status_label.config(
            text=f"Showing Solution {current_solution + 1} of {len(solutions)}"
        )

def next_solution():
    global current_solution
    if solutions:
        current_solution = (current_solution + 1) % len(solutions)
        show_solution()

def prev_solution():
    global current_solution
    if solutions:
        current_solution = (current_solution - 1) % len(solutions)
        show_solution()

board = [-1] * N
solve(board, 0)

root = tk.Tk()
root.title("N-Queens Visualizer")
root.resizable(False, False)

frame = tk.Frame(root, padx=10, pady=10)
frame.pack()

labels = []
for i in range(N):
    row = []
    for j in range(N):
        label = tk.Label(frame, text="", width=6, height=3,
                         borderwidth=2, relief="ridge",
                         font=("Arial", 14))
        label.grid(row=i, column=j, padx=2, pady=2)
        row.append(label)
    labels.append(row)

control_frame = tk.Frame(root, pady=10)
control_frame.pack()

tk.Button(control_frame, text="Previous", width=10, command=prev_solution).grid(row=0, column=0, padx=5)
tk.Button(control_frame, text="Next", width=10, command=next_solution).grid(row=0, column=1, padx=5)

status_label = tk.Label(root, text="", pady=5)
status_label.pack()

show_solution()

root.mainloop()