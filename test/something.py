import tkinter as tk

window = tk.Tk()
window.title('Light Game')

switches = [[0 for _ in range(5)] for _ in range(5)]
lights = [[None for _ in range(5)] for _ in range(5)]

def update_lights():
    for row in range(5):
        for col in range(5):
            if switches[row][col] == 0:
                lights[row][col].configure(bg='black')
            else:
                lights[row][col].configure(bg='yellow')

def toggle(row, col):
    if switches[row][col] == 0:
        switches[row][col] = 1
    else:
        switches[row][col] = 0
    update_lights()



for row in range(5):
    for col in range(5):
        button = tk.Button(window, width=10, height=5, command=lambda r=row, c=col: toggle(r, c))
        button.grid(row=row, column=col, padx=5, pady=5)
        lights[row][col] = button
        
window.mainloop()
