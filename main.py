from tkinter import *
import math

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps=0
timer=None
# ---------------------------- TIMER RESET ------------------------------- #
def reset_timer():
    window.after_cancel(timer)
    tick_label.config(text="")
    timer_label.config(text="Timer")
    bg_canva.itemconfig(timer_text, text=f"00:00")
    global reps
    reps=0

# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    global reps
    reps+=1
    work_sec=WORK_MIN*60
    short_break_sec=SHORT_BREAK_MIN*60
    long_break_sec=LONG_BREAK_MIN*60

    if reps==0:
        count_down(long_break_sec)
        timer_label.config(text="Long break", fg=RED)
    elif reps%2==0:
        count_down(short_break_sec)
        timer_label.config(text="Short break", fg=PINK)
    else:
        count_down(work_sec)
        timer_label.config(text="Working time", fg=GREEN)
# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def count_down(count):
    min=math.floor(count/60)
    sec=count%60
    if sec<10:
        sec=f"0{sec}"

    bg_canva.itemconfig(timer_text, text=f"{min}:{sec}")
    if count > 0:
        global timer
        timer = window.after(1000, count_down, count - 1)
    else:
        start_timer()
        check_reps=math.floor(reps/2)
        mark=""
        for _ in range(check_reps):
            mark+="✓"
        tick_label.config(text=mark, fg=GREEN)

# ---------------------------- UI SETUP ------------------------------- #
window=Tk()
window.title("Pomodoro app")
window.config(padx=100, pady=50, bg=YELLOW)

bg_canva=Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
photo=PhotoImage(file="tomato.png")
bg_canva.create_image(100,112, image=photo)
timer_text = bg_canva.create_text(100,130,text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))
bg_canva.grid(row=1, column=1)

timer_label=Label(text="Timer", fg=GREEN, font=(FONT_NAME, 50, "normal"), bg=YELLOW)
timer_label.grid(row=0, column=1)

tick_label=Label(fg=GREEN, font=(FONT_NAME, 30, "normal"), bg=YELLOW)
tick_label.grid(row=3, column=1)

start_btn=Button(text="Start", highlightthickness=0,command=start_timer)
start_btn.grid(row=2, column=0)

reset_btn=Button(text="Reset", highlightthickness=0, command=reset_timer)
reset_btn.grid(row=2, column=2)








window.mainloop()