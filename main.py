import tkinter as tk
import time
import threading
import math
import pyttsx3

root = tk.Tk()
root.title("Talking Clock")
root.geometry("420x520")
root.configure(bg="#FFF8E1")

canvas = tk.Canvas(root, width=340, height=340, bg="#FFF8E1", highlightthickness=0)
canvas.pack(pady=15)
canvas.create_oval(20, 20, 320, 320, fill="white", outline="#C49000", width=8)

for i, num in enumerate([12,1,2,3,4,5,6,7,8,9,10,11]):
    angle = math.radians(i * 30 - 90)
    x = 170 + 125 * math.cos(angle)
    y = 170 + 125 * math.sin(angle)
    canvas.create_text(x, y, text=str(num), font=("Arial", 16, "bold"))

canvas.create_oval(115, 105, 145, 145, fill="white", outline="black", width=3)
canvas.create_oval(195, 105, 225, 145, fill="white", outline="black", width=3)
canvas.create_oval(125, 118, 137, 132, fill="black")
canvas.create_oval(205, 118, 217, 132, fill="black")
canvas.create_arc(130, 190, 210, 250, start=200, extent=140, style="arc", width=5, outline="black")

hands = []
label = tk.Label(root, text="", font=("Arial", 28, "bold"), bg="#FFF8E1")
label.pack()

def draw_hands():
    global hands
    for h in hands:
        canvas.delete(h)
    hands = []
    now = time.localtime()
    ha = math.radians((now.tm_hour % 12 + now.tm_min/60) * 30 - 90)
    ma = math.radians(now.tm_min * 6 - 90)
    sa = math.radians(now.tm_sec * 6 - 90)
    hands.append(canvas.create_line(170,170,170+70*math.cos(ha),170+70*math.sin(ha),width=7,fill="black"))
    hands.append(canvas.create_line(170,170,170+100*math.cos(ma),170+100*math.sin(ma),width=5,fill="black"))
    hands.append(canvas.create_line(170,170,170+110*math.cos(sa),170+110*math.sin(sa),width=2,fill="red"))
    hands.append(canvas.create_oval(162,162,178,178,fill="black"))
    label.config(text=time.strftime("%I:%M:%S %p"))
    root.after(1000, draw_hands)

def speak():
    def run():
        engine = pyttsx3.init()
        now = time.localtime()
        engine.say(f"The time is {now.tm_hour % 12 or 12} {now.tm_min:02d}")
        engine.runAndWait()
    threading.Thread(target=run, daemon=True).start()

tk.Button(root, text="Tell the time", font=("Arial", 16, "bold"), bg="#FFC107", command=speak).pack(pady=12)
draw_hands()
root.mainloop()