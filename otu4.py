import tkinter as tk
from tkinter import messagebox

# ここに辞書を増やせば、自動で2問目、3問目と進みます
QUIZ_DATA = [
    {
        "question": "第1問：アルコール類が漏洩した場合、最も適切な初期対応は？",
        "options": ["乾いた布でふき取る", "水で流す", "通風を確保し火気を遠ざける", "放置する"],
        "answer": 2
    },
    {
        "question": "第2問：アルコール類の消防法上の定義で、炭素原子の数は何個から何個まで？",
        "options": ["1個から2個", "1個から3個", "1個から5個", "制限なし"],
        "answer": 1
    },
    {
        "question": "第3問：メタノールの炎の色に関する記述で正しいものは？",
        "options": ["明るい黄色", "濃い赤色", "ほとんど見えない青白色", "黒煙を伴う"],
        "answer": 2
    },
    {
        "question": "第4問：アルコール類の消防法上の定義で、炭素原子の数は何個から何個まで？",
        "options": ["1個から2個", "1個から3個", "1個から5個", "制限なし"],
        "answer": 1
    }
]

class QuizApp:
    def __init__(self, master):
        self.master = master
        self.master.title("危険物試験対策")
        self.master.geometry("500x550")
        
        self.current_index = 0  # 現在の問題番号
        
        # UIパーツ
        self.label_num = tk.Label(master, text="", font=("Arial", 10))
        self.label_num.pack(pady=10)
        
        self.label_question = tk.Label(
            master, text="", font=("MS Gothic", 11, "bold"),
            justify="left", wraplength=450, padx=20
        )
        self.label_question.pack(pady=10)
        
        self.buttons = []
        for i in range(4):
            btn = tk.Button(
                master, text="", font=("MS Gothic", 10),
                width=55, height=4, wraplength=400, 
                justify="left", anchor="w", padx=10,
                command=lambda i=i: self.check(i) # ボタンが押されたらcheck関数へ
            )
            btn.pack(pady=5, padx=20)
            self.buttons.append(btn)
            
        self.load_question()

    def load_question(self):
        """現在のインデックスに基づき問題を画面に表示する"""
        q = QUIZ_DATA[self.current_index]
        self.label_num.config(text=f"第 {self.current_index + 1} 問 / 全{len(QUIZ_DATA)}問")
        self.label_question.config(text=q["question"])
        
        for i, option_text in enumerate(q["options"]):
            self.buttons[i].config(text=option_text)

    def check(self, selected_index):
        """正誤判定を行い、次の問題へ進める"""
        correct_index = QUIZ_DATA[self.current_index]["answer"]
        
        if selected_index == correct_index:
            messagebox.showinfo("判定", "正解です！✅")
        else:
            messagebox.showwarning("判定", f"不正解です。❌\n正解は: {QUIZ_DATA[self.current_index]['options'][correct_index]}")

        # --- ここが重要：次の問題へ進む処理 ---
        self.current_index += 1 # 1足して次の番号にする
        
        if self.current_index < len(QUIZ_DATA):
            self.load_question() # まだ問題があれば次の画面へ
        else:
            messagebox.showinfo("終了", "お疲れ様でした！全問題が終了しました。")
            self.master.destroy() # アプリを閉じる

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()
