import tkinter as tk

class label:
    def __init__(self, _main, _text, _row, _column):
        self.main = _main
        self.text = _text
        self.row = _row
        self.column = _column

    def lab_maker(self):
        label = tk.Label(self.main, text=self.text)
        label.grid(row=self.row, column=self.column, sticky="n")
