import tkinter as tk
from tkinter import messagebox 

import button as bt
import label as lb
import text_ as tx

root = tk.Tk()
root.title("일기장")
#메인으로 쓸 공간 크기 설정
root.geometry("800x600")


# 사이드바 - 글을 차곡차곡 쌓을 곳 만들기
side_frame = tk.Frame(root, width=200, bg="lightgray")
#내용물에 따라 크기를 바꾸지 마라.(내장 라이브러리)
side_frame.pack_propagate(0)
side_frame.pack(side="left", fill="y", expand=False)
# 버튼을 아래로 내리기 위해 사이드바 0번째 행을 늘림
side_frame.grid_rowconfigure(0, weight=1)

#상단에는 +를 누르면 생길 타이틀 공간
side_up_frame = tk.Frame(side_frame, bg="lightgray")
side_up_frame.pack(side="top")
#하단에는 버튼을 위한 공간 분리
side_down_frame = tk.Frame(side_frame, bg="lightgray")
side_down_frame.pack(side="bottom")
#+를 누르면 버튼이 생성되고 버튼에서 글씨 생성 가능 함
def click_plus():

    side_title = tk.Frame(side_up_frame, bg="white", bd=1, relief="groove")
    side_title.pack(side="top", fill= "x", padx=5, pady=5)

    entry = tk.Entry(side_title)
    entry.insert(0, "제목 입력... ")
    entry.pack(side="left", fill="x", expand=True)

    # 반응하면 제목입력... 을 없앨 수 있는 로직
    def clear_entry(event):
        # 그냥 entry를 쓰면 그 안에 있는 글자를 가져오는 것이 아니기 때문에 false를 냄 글씨를 가져오는 get() 명령어가 필요함
        if entry.get() == "제목 입력... ":
            entry.delete(0, tk.END)

    entry.bind("<FocusIn>", clear_entry)

    #버튼으로 만들기
    def ent_btn_transport(event):
        global btn_transport

        user_title = entry.get()
        entry.destroy()
        
        btn_transport = tk.Button(side_title, text=user_title, relief="flat", command=diary_input)

        btn_transport.pack(fill="x")

    entry.bind("<Return>", ent_btn_transport)

    


#사이드바 하단에 + 버튼 생성
plus_btn = bt.button(side_down_frame, "+", 10, 1, 0, 0, click_plus)
plus_btn.btn_maker()



#사이드바 하단에 삭제 버튼 생성
del_btn = bt.button(side_down_frame, "삭제", 10, 1, 0, 1)
del_btn.btn_maker()


#메인공간 - 텍스트를 쓰는 공간 만들기
main_frame = tk.Frame(root, bg="white", width=600, height=600)
main_frame.pack(side="left", fill="both", expand=True)


#내용을 저장할 공간 생성
blank = []

# #저장을 내용이 저장되고 메인 페이지 비우기
def main_destory():
    global title_txt, main_txt
#     #제목 입력창에 있는 거 가져오기
    t = title_txt.blank.get("1.0", "end-1c")

    #내용 입력창에 있는 거 가져오기
    d = main_txt.blank.get("1.0", "end-1c")

    save_blank = {"제목":t, "내용": d}
#     #blank에 넣기
    blank.append(save_blank)
    
#     #저장 완료 메세지 창 띄우기
    messagebox.showinfo("저장완료", "일기장이 저장되었습니다.")
    
#     # 화면 비우기
    for widget in main_frame.winfo_children():
        widget.destroy()

# 버튼을 아래로 내리기 위해 사이드바 0번쨰 행을 늘림

# 클릭할 때 불러올 수 있도록 함수로 지정
def diary_input():
    global title_txt, main_txt
    
    for widget in main_frame.winfo_children():
        widget.destroy()

    main_frame.grid_columnconfigure(0, weight=0)
    main_frame.grid_columnconfigure(1, weight=1)
    
    main_frame.grid_rowconfigure(0, weight=0)
    main_frame.grid_rowconfigure(1, weight=1)
    main_frame.grid_rowconfigure(2, weight=0)
    
    # 메인 공간 - 제목 라벨 생성
    title_label = lb.label(main_frame, "제목:", 0, 0)
    title_label.lab_maker()
    #제목 입력창
    title_txt = tx.text_(main_frame, 50,1, 0, 1)
    title_txt.txt_maker()

    # 메인 공간 - 내용 라벨 생성
    content_label = lb.label(main_frame, "내용:", 1, 0)
    content_label.lab_maker()
    #내용 입력창
    main_txt = tx.text_(main_frame,50, 10 , 1, 1)
    main_txt.txt_maker()

    #하단에 저장하기 만들기
    save_btn = bt.button(main_frame, "저장", 10, 1, 2, 1, main_destory)
    save_btn.save_maker()
    

root.mainloop()