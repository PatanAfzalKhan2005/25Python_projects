import tkinter as tk
import random
from collections import deque

ROWS = 20
COLS = 20
CELL = 30

maze = []
start = (0, 0)
end = (ROWS - 1, COLS - 1)

# ---------------- MAZE GENERATION ----------------

def generate_maze():
    global maze
    maze = [[1 for _ in range(COLS)] for _ in range(ROWS)]

    def dfs(r, c):
        maze[r][c] = 0
        directions = [(2,0), (-2,0), (0,2), (0,-2)]
        random.shuffle(directions)

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < ROWS and 0 <= nc < COLS and maze[nr][nc] == 1:
                maze[r + dr//2][c + dc//2] = 0
                dfs(nr, nc)

    dfs(0, 0)
    draw_maze()

# ---------------- DRAW MAZE ----------------

def draw_maze():
    canvas.delete("all")

    for r in range(ROWS):
        for c in range(COLS):
            color = "#333333" if maze[r][c] == 1 else "#F2F2F2"
            canvas.create_rectangle(
                c*CELL, r*CELL,
                c*CELL+CELL, r*CELL+CELL,
                fill=color,
                outline="black"
            )

    # Start & Goal white
    canvas.create_rectangle(
        start[1]*CELL, start[0]*CELL,
        start[1]*CELL+CELL, start[0]*CELL+CELL,
        fill="white", outline="black"
    )

    canvas.create_rectangle(
        end[1]*CELL, end[0]*CELL,
        end[1]*CELL+CELL, end[0]*CELL+CELL,
        fill="white", outline="black"
    )

# ---------------- SOLVE MAZE ----------------

def solve_maze():
    queue = deque([start])
    visited = set([start])
    parent = {}

    # Agent (red circle)
    agent = canvas.create_oval(
        start[1]*CELL+6, start[0]*CELL+6,
        start[1]*CELL+CELL-6, start[0]*CELL+CELL-6,
        fill="red"
    )

    # -------- PHASE 1: EXPLORATION (BLUE) --------
    while queue:
        r, c = queue.popleft()

        if (r, c) != start and (r, c) != end:
            canvas.create_rectangle(
                c*CELL, r*CELL,
                c*CELL+CELL, r*CELL+CELL,
                fill="#87CEFA",
                outline="black"
            )

        root.update()
        root.after(10)

        if (r, c) == end:
            break

        for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:
            nr, nc = r+dr, c+dc
            if 0 <= nr < ROWS and 0 <= nc < COLS:
                if maze[nr][nc] == 0 and (nr,nc) not in visited:
                    queue.append((nr,nc))
                    visited.add((nr,nc))
                    parent[(nr,nc)] = (r,c)

    root.after(500)

    # -------- PHASE 2: FIND CORRECT PATH --------
    path = []
    node = end
    while node != start:
        path.append(node)
        node = parent[node]
    path.append(start)
    path.reverse()

    # Paint green path
    for r, c in path:
        canvas.create_rectangle(
            c*CELL, r*CELL,
            c*CELL+CELL, r*CELL+CELL,
            fill="#32CD32",
            outline="black"
        )

    root.update()
    root.after(500)

    # -------- PHASE 3: AGENT MOVES ON GREEN PATH --------
    for r, c in path:
        canvas.coords(
            agent,
            c*CELL+6, r*CELL+6,
            c*CELL+CELL-6, r*CELL+CELL-6
        )
        root.update()
        root.after(50)

# ---------------- GUI ----------------

root = tk.Tk()
root.title("Maze Intelligent Agent Simulation")
root.configure(bg="#222222")

canvas = tk.Canvas(
    root,
    width=COLS*CELL,
    height=ROWS*CELL,
    bg="#222222",
    highlightthickness=0
)
canvas.pack(pady=20)

frame = tk.Frame(root, bg="#222222")
frame.pack()

tk.Button(
    frame,
    text="Generate Maze",
    command=generate_maze,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 10, "bold"),
    width=15
).pack(side="left", padx=10)

tk.Button(
    frame,
    text="Solve Maze",
    command=solve_maze,
    bg="#2196F3",
    fg="white",
    font=("Arial", 10, "bold"),
    width=15
).pack(side="left", padx=10)

generate_maze()
root.mainloop()