from tkinter import *
import time
from tkinter import messagebox

root = Tk()
root.geometry("300x200")
root.title("Time Counter")

hour = StringVar()
hour.set("00")

minute = StringVar()
minute.set("00")

second = StringVar()
second.set("00")

running = False

def starttime():
    global running
    running = True
    try:
        temp = (int(hour.get())*3600) + (int(minute.get())*60) + int(second.get())
    except:
        print("Please enter only numbers!")
        return
    while temp > -1 and running:
        mins,secs = divmod(temp,60)
        hours = 0
        if mins >= 60:
            hours, mins = divmod(mins,60)
        hour.set(f"{hours:02d}")
        minute.set(f"{mins:02d}")
        second.set(f"{secs:02d}")
        root.update()
        time.sleep(1)
        if temp == 0 and running:
            messagebox.showinfo("Your timer has ended","Time's up")
        temp -= 1

def restart():
    global running
    running = False
    hour.set("00")
    minute.set("00")
    second.set("00")

hourentry=Entry(root, width=3, font=("Arial",18,"bold"), textvariable=hour)
hourentry.place(x=80,y=20)

minuteentry=Entry(root, width=3, font=("Arial",18,"bold"), textvariable=minute)
minuteentry.place(x=130,y=20)

secondentry=Entry(root, width=3, font=("Arial",18,"bold"), textvariable=second)
secondentry.place(x=180,y=20)

setbutton=Button(root,text="Set Time Countdown",command=starttime)
setbutton.place(x=70,y=150)

restartbutton=Button(root,text="Restart",command=restart)
restartbutton.place(x=180,y=150)

root.mainloop()
