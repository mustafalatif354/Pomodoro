from tkinter import *
import math
# ----------------CONSTANTS---------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer = None # these are global variables to keep track of the number of repetitions and the timer object

# ----------------TIMER MECHANISM---------------- #

def start_timer():
    global reps
    reps += 1
    if reps % 2 == 1:
        count_down(WORK_MIN * 60) # converts minutes to seconds
        label.config(text = "Work", fg = GREEN)
    elif reps % 2 == 0 and reps % 8 != 0:
        count_down(SHORT_BREAK_MIN * 60)
        label.config(text = "Break", fg = PINK)
    elif reps % 8 == 0:
        count_down(LONG_BREAK_MIN * 60)
        label.config(text = "Break", fg = RED)

def reset_timer():
    global timer
    window.after_cancel(timer) # cancels the scheduled function call
    canvas.itemconfig(timer_text, text = "00:00")
    label.config(text = "Timer")
    global reps
    reps = 0
    check_mark.config(text = "")

# ----------------COUNTDOWN MECHANISM---------------- #

def count_down(count):

    minutes = math.floor(count / 60) # calculates the number of minutes, rounds down to the nearest integer
    seconds = count % 60 # calculates the remaining seconds    
    canvas.itemconfig(timer_text, text = f"{minutes:02d}:{seconds:02d}") # dynamic typing is changing the type of variable on the fly, here we are changing the text of the timer_text item on the canvas to show the remaining time in mm:ss format, :02d ensures two digits with leading zero if necessary
    # :02d is a format specifier that ensures the number is at least 2 digits long, padding with leading zeros if necessary
    if count > 0:
        global timer
        timer = window.after(1000, count_down, count-1) # calls the function specified after given time in milliseconds. Now it will call count_down after 1000ms (1 second) with argument count-1
    else:
        start_timer() # when the countdown reaches 0, start the timer again for the next session
        if reps % 2 == 0:
            check_mark.config(text = "✔" * (reps // 2)) # adds a check mark for each completed work session

# ----------------UI setup---------------- # # the canvas widget is used to display images and text in a window and one on top of another
window = Tk()
window.title("Pomodoro")
window.config(padx = 100, pady = 50, bg = YELLOW)
# count_down(5) # initial call to the countdown function to start the countdown, starts from 5 seconds


label = Label(text = "Timer", fg = GREEN, bg = YELLOW, font = (FONT_NAME, 50))
label.grid(column=1, row=0)

canvas = Canvas(width = 200, height = 224, bg= YELLOW, highlightthickness= 0)
tomato_img = PhotoImage(file = "tomato.png")
canvas.create_image(100, 112, image = tomato_img) # PhotoImage is the file format used by Tkinter for images
timer_text = canvas.create_text(100, 130, text=("00:00"), fill = "white", font = (FONT_NAME, 35, "bold"))
canvas.grid(column=1, row=1)

button = Button(text = "Start", highlightthickness=0, command=start_timer)
button.grid(column=0, row=2)
button2 = Button(text = "Reset", highlightthickness=0, command=reset_timer)
button2.grid(column=2, row=2)

check_mark = Label(fg = GREEN, bg = YELLOW, font = (FONT_NAME, 20))
check_mark.grid(column=1, row=3)

window.mainloop() # GUI programs run in an infinite loop that waits for an event to occur and process the event as long as the window is not closed by the user

