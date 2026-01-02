import tkinter as tk
global main_frame

#입력창 클래스 생성
class text_:
    def __init__(self,_main, _width, _height, _row, _column):
        self.main = _main
        self.width = _width
        self.height = _height
        self.row = _row
        self.column = _column
        self.blank = None

    def txt_maker(self):
        self.blank = tk.Text(self.main, width=self.width, height=self.height)
        self.blank.grid(row=self.row, column=self.column, sticky="ew")
