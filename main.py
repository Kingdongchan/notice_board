import tkinter as tk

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

# +버튼 - 사이드바에 선택할 수 있는 버튼을 만듬

root.mainloop()