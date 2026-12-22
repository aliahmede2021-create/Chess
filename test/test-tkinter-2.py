import tkinter as tk

#colours = ["#563a12", "#9f9362"]
root = tk.Tk()
root.title('Grid')

for row in range(8):
    for col in range(8):
        tk.Button(root, text='Grid', width=10, height=5).grid(row=row, column=col)

tk.Button(root, text='Span 2 columns', height=5).grid(row=3, column=0, columnspan=2, sticky='ew',)

root.mainloop()
