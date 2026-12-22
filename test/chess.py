import tkinter as tk





window = tk.Tk()
window.geometry("1200x768")
window.title('Chess')
colors = ["#563a12", "#9f9362"]
canvas = tk.Canvas(window, width=1200, height=768)
canvas.grid(row=8, column=8)

board = [[None for _ in range(8)] for _ in range(8)]
for row in range(8):
    for col in range(8):
        x1 = col * 90
        y1 = (row) * 90
        x2 = x1 + 60
        y2 = y1 + 60
        color = colors[1 if (row + col) % 2 == 0 else 0]
        board[row][col] = canvas.create_rectangle(x1, y1, x2, y2, outline='black', fill=color, width=2)

#board[0][0] = canvas.create_rectangle(60,430, 120, 490, outline='black', fill='red', width=2)
#board[0][1] = canvas.create_rectangle(60,360,120, 420, outline='black', fill='blue', width=2)
#board[0][2] = canvas.create_rectangle(120,300,180, 360, outline='black', fill='black', width=2)
#board[0][3] = canvas.create_rectangle(500,40,1000, 80, outline='black', fill='yellow', width=2)

window.mainloop()
