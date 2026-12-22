import tkinter as tk

def toggle(row, col):
    if board[row][col] == 0:
        board[row][col] = 1
    else:
        board[row][col] = 0
    switch_lights()

def switch_lights():
    [lights[row][col].configure(bg='black') if board[row][col] == 0 else lights[row][col].configure(bg='yellow') for row in range(8) for col in range(8)]


window = tk.Tk()
window.title('Light Switch Puzzle')
board = [[0 for _ in range(8)] for _ in range(8)]
lights = [[None for _ in range(8)] for _ in range(8)]
for row in range(8):
    for col in range(8):
        switch_button = tk.Button(window, width=10, height=5, bg='black', command=lambda r=row, c=col: toggle(r,c))
        switch_button.grid(row=row, column=col, padx=5, pady=5)
        lights[row][col] = switch_button

window.mainloop()
