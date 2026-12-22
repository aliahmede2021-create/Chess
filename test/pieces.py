
import tkinter as tk

pieces = [
    ["♜", "♞", "♝", "♛", "♚", "♝", "♞", "♜"],
    ["♟", "♟", "♟", "♟", "♟", "♟", "♟", "♟"],
    [" ", " ", " ", " ", " ", " ", " ", " "],
    [" ", " ", " ", " ", " ", " ", " ", " "],
    [" ", " ", " ", " ", " ", " ", " ", " "],
    [" ", " ", " ", " ", " ", " ", " ", " "],
    ["♙", "♙", "♙", "♙", "♙", "♙", "♙", "♙"],
    ["♖", "♘", "♗", "♕", "♔", "♗", "♘", "♖"]
]

root = tk.Tk()
root.title("My Chess Game")

for row in range(8):
    for col in range(8):

        colour = "#c5b58a" if (row + col) % 2 == 0 else "#563a12"

        square = tk.Label(
            root,
            text=pieces[row][col],
            width=5,
            height=2,
            font=("DejaVu Sans", 25),
            bg=colour
        )

        square.grid(row=row, column=col)

root.mainloop()

