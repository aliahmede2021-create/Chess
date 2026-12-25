import tkinter as tk

window = tk.Tk()
window.geometry("1200x968")
window.title('Chess')
colors = ["#563a12", "#9f9362"]
canvas = tk.Canvas(window, width=1200, height=968)
canvas.grid(row=8, column=8)
#button = tk.Button(window, text='hello', width=5, height=10)

board = [[None for _ in range(8)] for _ in range(8)]
move_board = [[None for _ in range(8)] for _ in range(8)]
for row in range(8):
    for col in range(8):
        x1 = col * 90
        y1 = (row) * 90
        x2 = x1 + 90
        y2 = y1 + 90
        color = colors[1 if (row + col) % 2 == 0 else 0]
        board[row][col] = canvas.create_rectangle(x1, y1, x2, y2, outline='black', fill=color, width=2)
        #button.grid(row=row, column=col)
        #move_board[row][col] = button
window.mainloop()
