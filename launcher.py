import tkinter as tk
import subprocess
import sys

# ----------------------------
# เปิดเกม XO
# ----------------------------
def open_xo():
    subprocess.Popen([sys.executable, "game.py"])

# ----------------------------
# เปิดเกม Snake
# ----------------------------
def open_snake():
    subprocess.Popen([sys.executable, "snake.py"])

# ----------------------------
# สร้างหน้าต่าง
# ----------------------------
root = tk.Tk()

# ไอคอนโปรแกรม
try:
    root.iconbitmap("assets/launcher.ico")
except Exception as e:
    print("โหลดไอคอนไม่ได้:", e)

root.title("Game Launcher")
root.geometry("500x420")
root.resizable(False, False)
root.configure(bg="#1f2937")

# ----------------------------
# หัวข้อ
# ----------------------------
title = tk.Label(
    root,
    text="🎮 GAME LAUNCHER 🎮",
    font=("Arial", 22, "bold"),
    fg="white",
    bg="#1f2937"
)
title.pack(pady=30)

subtitle = tk.Label(
    root,
    text="Choose Your Game",
    font=("Arial", 12),
    fg="lightgray",
    bg="#1f2937"
)
subtitle.pack(pady=5)

# ----------------------------
# ปุ่ม XO
# ----------------------------
btn_xo = tk.Button(
    root,
    text="⭕ XO GAME ❌",
    font=("Arial", 16, "bold"),
    bg="#3b82f6",
    fg="white",
    width=20,
    height=2,
    cursor="hand2",
    command=open_xo
)
btn_xo.pack(pady=15)

# ----------------------------
# ปุ่ม Snake
# ----------------------------
btn_snake = tk.Button(
    root,
    text="🐍 SNAKE GAME",
    font=("Arial", 16, "bold"),
    bg="#10b981",
    fg="white",
    width=20,
    height=2,
    cursor="hand2",
    command=open_snake
)
btn_snake.pack(pady=15)

# ----------------------------
# ปุ่ม Exit
# ----------------------------
btn_exit = tk.Button(
    root,
    text="EXIT",
    font=("Arial", 13, "bold"),
    bg="#ef4444",
    fg="white",
    width=15,
    cursor="hand2",
    command=root.destroy
)
btn_exit.pack(pady=30)

# ----------------------------
# เริ่มโปรแกรม
# ----------------------------
root.mainloop()