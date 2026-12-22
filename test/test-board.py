import tkinter as tk


class Layout(tk.Tk):
    colours = ["#563a12", "#9f9362"]#square colours dark then light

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
                x1 = col * 90
                y1 = (7-row) * 90
                x2 = x1 + 90
                y2 = y1 + 90
                colour = self.colours[self.colourindex] 
                self.board[row][col] = self.canvas.create_rectangle(x1, y1, x2, y2, fill=colour)

                self.changecolours()
board = Layout()
board.drawboard()
board.mainloop()

