import tkinter as tk
from tkinter import messagebox
import heapq
import random

ROWS = 5
COLS = 5
CELL_SIZE = 60
DELAY = 200

START = (0, 0)
GOAL = (ROWS - 1, COLS - 1)

def log(msg):
    print(msg)

def generate_maze():
    global maze
    maze = [[0 for _ in range(COLS)] for _ in range(ROWS)]

    for r in range(ROWS):
        for c in range(COLS):
            if random.random() < 0.25:
                maze[r][c] = 1

    maze[START[0]][START[1]] = 0
    maze[GOAL[0]][GOAL[1]] = 0

generate_maze()

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def get_neighbors(node):
    r, c = node
    directions = [(-1,0),(1,0),(0,-1),(0,1)]
    neighbors = []

    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < ROWS and 0 <= nc < COLS and maze[nr][nc] == 0:
            neighbors.append((nr, nc))
    return neighbors

class AStarMazeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("A* Maze Solver (5x5)")

        self.canvas = tk.Canvas(root,
                                width=COLS * CELL_SIZE,
                                height=ROWS * CELL_SIZE,
                                bg="white")
        self.canvas.pack()

        self.info_label = tk.Label(root, text="Iteration: 0 | Current: (0,0)")
        self.info_label.pack()

        btn_frame = tk.Frame(root)
        btn_frame.pack()

        tk.Button(btn_frame, text="Solve A*", command=self.solve).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="New Maze", command=self.new_maze).grid(row=0, column=1, padx=5)

        self.rects = {}
        self.steps = 0

        self.draw_maze()

    def draw_maze(self):
        self.canvas.delete("all")
        self.rects.clear()

        for r in range(ROWS):
            for c in range(COLS):
                x1 = c * CELL_SIZE
                y1 = r * CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE

                color = "black" if maze[r][c] == 1 else "white"

                if (r, c) == START:
                    color = "green"
                elif (r, c) == GOAL:
                    color = "red"

                rect = self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=color, outline="gray"
                )

                self.rects[(r, c)] = rect

    def color_cell(self, cell, color):
        if cell not in [START, GOAL]:
            self.canvas.itemconfig(self.rects[cell], fill=color)
            self.root.update()

    def update_info(self, coord):
        self.steps += 1
        msg = f"Iteration: {self.steps} | Current: {coord}"
        self.info_label.config(text=msg)
        log(msg)

    def reconstruct_path(self, came_from, current):
        path = []
        while current in came_from:
            path.append(current)
            current = came_from[current]
        path.reverse()
        return path

    def solve(self):
        self.steps = 0

        open_set = []
        heapq.heappush(open_set, (0, START))

        came_from = {}
        g_score = {START: 0}
        f_score = {START: heuristic(START, GOAL)}

        visited = set()

        log("\n--- A* Algorithm Started ---")

        while open_set:
            _, current = heapq.heappop(open_set)

            if current in visited:
                continue

            visited.add(current)
            self.update_info(current)

            log(f"Visiting: {current}")
            log(f"Open Set: {open_set}")
            log(f"Visited: {visited}")

            if current == GOAL:
                path = self.reconstruct_path(came_from, current)

                log(f"Goal reached! Path: {path}")

                for step in path:
                    self.color_cell(step, "blue")
                    self.root.after(DELAY)

                messagebox.showinfo("Success", "Path found!")
                return

            if current != START:
                self.color_cell(current, "lightblue")

            self.root.update()
            self.root.after(DELAY)

            for neighbor in get_neighbors(current):
                tentative_g = g_score[current] + 1

                log(f"Checking neighbor: {neighbor}, tentative_g: {tentative_g}")

                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f = tentative_g + heuristic(neighbor, GOAL)

                    heapq.heappush(open_set, (f, neighbor))

                    log(f"Updated: {neighbor}, f: {f}")

                    if neighbor != GOAL:
                        self.color_cell(neighbor, "yellow")

        log("No path found.")
        messagebox.showerror("Failed", "No path found!")
    
    def new_maze(self):
        generate_maze()
        self.draw_maze()

if __name__ == "__main__":
    root = tk.Tk()
    app = AStarMazeGUI(root)
    root.mainloop()