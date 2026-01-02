import tkinter as tk

#버튼 클래스 생성
class button:
    def __init__ (self, _main, _text, _padx, _pady, _row, _column):
        self.main = _main
        self.text = _text
        self.padx = _padx
        self.pady = _pady
        self.row = _row
        self.column = _column

    def btn_maker (self):
        btn = tk.Button(self.main, text=self.text, padx=self.padx, pady=self.pady)
        btn.grid(row=self.row, column=self.column, sticky="sw")

# 라벨 클래스 생성
class label:
    def __init__(self, _main, _text, _width, _height , _row, _column):
        self.main = _main
        self.text = _text
        self.width = _width
        self.height = _height
        self.row = _row
        self.column = _column

    def lab_maker(self):
        label = tk.Button(self.main, text=self.text, width=self.width, height=self.height)
        label.grid(row=self.row, column=self.column)


root = tk.Tk()
root.title("일기장")
#메인으로 쓸 공간 크기 설정
root.geometry("1200x800")

# 사이드바 - 글을 차곡차곡 쌓을 곳 만들기
side_frame = tk.Frame(root, width=200, bg="lightgray")
side_frame.pack(side="left", fill="y")
# 버튼을 아래로 내리기 위해 사이드바 0번쨰 행을 늘림

side_frame.grid_rowconfigure(0, weight=1)

#메인공간 - 텍스트를 쓰는 공간 만들기
main_frame = tk.Frame(root, width=600, bg="white")
main_frame.pack(side="left", fill="both")

#사이드바 하단에 + 버튼 생성
plus_btn = button(side_frame, "+", 10, 1, 0, 0)
plus_btn.btn_maker()

#사이드바 하단에 삭제 버튼 생성
del_btn = button(side_frame, "삭제", 10, 1, 0, 1)
del_btn.btn_maker()

root.mainloop()