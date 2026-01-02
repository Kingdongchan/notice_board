import tkinter as tk
from tkinter import messagebox 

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
    
    def save_maker (self):
        btn = tk.Button(self.main, text=self.text, padx=self.padx, pady=self.pady, command=main_destory)
        btn.grid(row=self.row, column=self.column, sticky="se")
# 라벨 클래스 생성
class label:
    def __init__(self, _main, _text, _row, _column):
        self.main = _main
        self.text = _text
        self.row = _row
        self.column = _column

    def lab_maker(self):
        label = tk.Label(self.main, text=self.text)
        label.grid(row=self.row, column=self.column)

#입력창 클래스 생성
class text_:
    def __init__(self, _width, _height, _row, _column):
        self.width = _width
        self.height = _height
        self.row = _row
        self.column = _column
        self.blank = None

    def txt_maker(self):
        self.blank = tk.Text(main_frame, width=self.width, height=self.height)
        self.blank.grid(row=self.row, column=self.column)

root = tk.Tk()
root.title("일기장")
#메인으로 쓸 공간 크기 설정
root.geometry("800x600")


# 사이드바 - 글을 차곡차곡 쌓을 곳 만들기
side_frame = tk.Frame(root, width=200, bg="lightgray")
side_frame.pack(side="left", fill="y")
# 버튼을 아래로 내리기 위해 사이드바 0번쨰 행을 늘림
side_frame.grid_rowconfigure(0, weight=1)

#사이드바 하단에 + 버튼 생성
plus_btn = button(side_frame, "+", 10, 1, 0, 0)
plus_btn.btn_maker()

#사이드바 하단에 삭제 버튼 생성
del_btn = button(side_frame, "삭제", 10, 1, 0, 1)
del_btn.btn_maker()


#메인공간 - 텍스트를 쓰는 공간 만들기
main_frame = tk.Frame(root, width=600, bg="white")
main_frame.pack(side="left", fill="both")
# 버튼을 아래로 내리기 위해 사이드바 0번쨰 행을 늘림
main_frame.grid_rowconfigure(0, weight=1)
# 클릭할 때 불러올 수 있도록 함수로 지정

def diary_input():
    global title_txt, main_txt
    # 메인 공간 - 제목 라벨 생성
    title_label = label(main_frame, "제목:", 0, 0)
    title_label.lab_maker()
    #제목 입력창
    title_txt = text_(50,1, 0, 1)
    title_txt.txt_maker()

    # 메인 공간 - 내용 라벨 생성
    content_label = label(main_frame, "내용:", 1, 0)
    content_label.lab_maker()
    #내용 입력창
    main_txt = text_(50, 30 , 1, 1)
    main_txt.txt_maker()

    #하단에 저장하기 만들기
    save_btn = button(main_frame, "저장", 10, 1, 2, 1)
    save_btn.save_maker()

#내용을 저장할 공간 생성
blank = []

#저장을 내용이 저장되고 메인 페이지 비우기
def main_destory():
    global title_txt, main_txt
    #제목 입력창에 있는 거 가져오기
    t = title_txt.blank.get("1.0", "end-1c")

    #내용 입력창에 있는 거 가져오기
    d = main_txt.blank.get("1.0", "end-1c")

    save_blank = {"제목":t, "내용": d}
    #blank에 넣기
    blank.append(save_blank)
    
    #저장 완료 메세지 창 띄우기
    messagebox.showinfo("저장완료", "일기장이 저장되었습니다.")
    
    # 화면 비우기
    for widget in main_frame.winfo_children():
        widget.destroy()

root.mainloop()