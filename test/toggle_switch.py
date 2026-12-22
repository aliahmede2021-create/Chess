import tkinter as tk

root = tk.Tk()
root.title('Ligh Switch puzzle')
colours = ["#563a12", "#9f9362"]
board = [[0 for _ in range(8)] for _ in range(8)]
for row in range(8):
    for col in range(8):
        color = colours[1 if (row + col) % 2 == 0 else 0]
        switch_button = tk.Button(root, width=10, height=5, bg=color, command=None)
        board[row][col] = color

root.mainloop()
