import tkinter as tk

class Board(tk.Tk):
    colours = ["#563a12", "#9f9362"]
    def __init__(self, n=8):
        super().__init__()
        self.n = n
        self.leftframe = tk.Frame(self)
        self.leftframe.grid(row=0, column=0, rowspan=10, padx=100)
        self.middleframe = tk.Frame(self)
        self.middleframe.grid(row=0, column=8, rowspan=8)
        self.canvas = tk.Canvas(self, width=1200, height=768, )
        self.canvas.grid(row=0, column=1, columnspan=8, rowspan=8)
        self.board = [[None for row in range(n)] for col in range(n)]
        self.colourindex = 0

    def changecolours(self):
        self.colourindex = (self.colourindex + 1) % 2

    def drawboard(self):
        for col in range(self.n):
            self.changecolours()
            for row in range(self.n):
                x1 = (7 - col) * 60
                #y1 = (7 - row) * 60
                y1 = row * 60
                x2 = x1 + 60
                y2 = y1 + 60
                color = self.colours[1 if (row + col) % 2 == 0 else 0]
                self.board[row][col] = self.canvas.create_rectangle(x1, y1, x2, y2, fill=color)


board = Board()
board.drawboard()
board.mainloop()
