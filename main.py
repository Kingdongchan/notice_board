import tkinter as tk

#버튼 클래스 만들기
class button:
    def __init__ (self, _main, _text, _padx, _pady, _command, _row, _column):
        self.main = _main
        self.text = _text
        self.padx = _padx
        self.pady = _pady
        self.command = _command
        self.row = _row
        self.column = _column

    def btn_maker (self):
        btn = tk.Button(self.main, text=self.text, padx=self.padx, pady=self.pady)
        btn.grid(row=self.row, column=self.column)

root = tk.Tk()
root.title("일기장")
#메인으로 쓸 공간 크기 설정
root.geometry("1200x800")

# 사이드바 - 글을 차곡차곡 쌓을 곳 만들기
side_frame = tk.Frame(root, width=100)
side_frame.pack(side="left")

#메인공간 - 텍스트를 쓰는 공간 만들기
main_frame = tk.Frame(root, width=600)
main_frame.pack(side="left")


root.mainloop()