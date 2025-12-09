from tkinter import *
import time
from tkinter import messagebox
root = Tk()
root.geometry("300x200")
root.title("Time Counter")

hour = StringVar()
hour.set("00")

minute=StringVar()
minute.set("00")

second=StringVar()
second.set("00")

def starttime ():
    try: 
        temp = (int(hour.get())*3600) + (int(minute.get())*60) + (int(second.get()))
    except:
        print("Please enter only numbers!")
    while temp >-1:
        mins,secs=divmod(temp,60)
        hours=00
        if mins > 60:
            hours, mins = divmod(mins,60)
        hour.set("{00:2d}".format(hours))
        minute.set("{00:2d}".format(mins))
        second.set("{00:2d}".format(secs))
        root.update()
        time.sleep(1)
        if temp == 0:
            messagebox.showinfo("Your timer has ended", "Time's up")
        temp=temp-1

          

hourentry=Entry(root, width=3, font=("Arial",18,"bold"),textvariable=hour)
hourentry.place(x=80,y=20)

minuteentry=Entry(root, width=3,font=("Arial",18,"bold"),textvariable=minute)
minuteentry.place(x=130,y=20)

secondentry=Entry(root, width=3,font=("Arial",18,"bold"),textvariable=second)
secondentry.place(x=180,y=20)


setbutton=Button(root,text="Set Time Countdown",command=starttime)
setbutton.place(x=70,y=150)


root.mainloop()