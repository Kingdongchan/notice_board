import tkinter as tk
global main_destory

class button:
    def __init__ (self, _main, _text, _padx, _pady, _row, _column, _command=None):
        self.main = _main
        self.text = _text
        self.padx = _padx
        self.command = _command
        self.pady = _pady
        self.row = _row
        self.column = _column

    def btn_maker (self):
        btn = tk.Button(self.main, text=self.text, padx=self.padx, pady=self.pady, command=self.command)
        btn.grid(row=self.row, column=self.column, sticky="sw")
    
    def save_maker (self):
        btn = tk.Button(self.main, text=self.text, padx=self.padx, pady=self.pady, command=self.command)
        btn.grid(row=self.row, column=self.column, sticky="e", pady=10)
