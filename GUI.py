#Jesuloluwa Ebofin
import tkinter as tk
from clock import Clock

clock = Clock()

#Functions
def update_display(): #refreshs the screen
    label1_time.config(text=str(clock))

def set_time(): #sets the time
    pick = monthBox.curselection()
    month_index = pick[0] + 1
    day = int(dayBox.get(dayBox.curselection()))
    year_val = int(yearBox.get(yearBox.curselection()))
    hour = int(hourBox.get(hourBox.curselection()))
    minute = int(minuteBox.get(minuteBox.curselection()))
    second = int(secondBox.get(secondBox.curselection()))
    success = clock.setClock(hour, minute, second, month_index, day, year_val)

    if success:
        update_display()
    else:
        label1_time.config(text="Invalid Date/Time")

def increase_day():
    clock.increaseDay()
    update_display()

def decrease_day():
    clock.decreaseDay()
    update_display()

def increase_second():
    clock.increaseSecond()
    update_display()

def decrease_second():
    clock.decreaseSecond()
    update_display()

#Listbox options
month = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
days = []
for x in range(1, 32):
    days.append(x)
    
year = []
for x in range(1900, 2101):
    year.append(x)

hours=[]
for x in range(0, 24):
    hours.append(x)

minutes = []
for x in range(0, 60):
    minutes.append(x)

seconds = []
for x in range(0, 60):
    seconds.append(x)

#Window creation    
screen = tk.Tk()
screen.title("Clock")
screen.geometry ("550x700")

#Frames
frame1 = tk.Frame(screen, bg ="lightblue")
frame1.place(relx = 0.075, rely = 0.1, relwidth=0.85, relheight=0.07)  

frame2 = tk.Frame(screen, bg ="lightblue")
frame2.place(relx = 0.0, rely = 0.2, relwidth=1.0, relheight=0.5)

frame3 = tk.Frame(screen, bg ="lightblue")
frame3.place(relx = 0.075, rely = 0.75, relwidth=0.85, relheight=0.2) 

#Labels
label1 = tk.Label(frame1, text = "Current Time")
label1.place(relx = 0.45, rely = 0.1)
label1_time = tk.Label(frame1, text = str(clock))
label1_time.place(relx = 0.38, rely = 0.55)

monthL = tk.Label(frame2, text = "Month")
monthL.place(relx = 0.05, rely = 0.1)

dayL = tk.Label(frame2, text = "Day")
dayL.place(relx = 0.25, rely = 0.1)

yearL = tk.Label(frame2, text = "Year")
yearL.place(relx = 0.38, rely = 0.1)

hourL = tk.Label(frame2, text = "Hour")
hourL.place(relx = 0.52, rely = 0.1)

minuteL = tk.Label(frame2, text = "Minute")
minuteL.place(relx = 0.65, rely = 0.1)

secondL = tk.Label(frame2, text = "Second")
secondL.place(relx = 0.8, rely = 0.1)

#Buttons
setTime = tk.Button(frame3, text = "Set Time", command = set_time)
setTime.place(relx = 0.01, rely = 0.1)

increaseDay = tk.Button(frame3, text = "Increase Day", command = increase_day)
increaseDay.place(relx = 0.15, rely = 0.1)

decreaseDay = tk.Button(frame3, text = "Decrease Day", command = decrease_day)
decreaseDay.place(relx = 0.35, rely = 0.1)

increaseSecond = tk.Button(frame3, text = "Increase Second", command = increase_second)
increaseSecond.place(relx = 0.55, rely = 0.1)

decreaseSecond = tk.Button(frame3, text = "Decrease Second", command = decrease_second)
decreaseSecond.place(relx = 0.78, rely = 0.1)

quitScreen = tk.Button(frame3, text = "Quit", command = screen.destroy)
quitScreen.place(relx = 0.45, rely = 0.3)

#Lists
scrollBar = tk.Scrollbar(frame2, orient = "vertical")
monthBox = tk.Listbox(frame2, width = 12, exportselection = 0, yscrollcommand = scrollBar.set, selectmode = "single")
#insert list items
for x in range(len(month)):
    monthBox.insert("end", month[x])
    
monthBox.place(relx = 0.05, rely = 0.15)
monthBox.select_set(0)
#insert scrollbar
scrollBar.config(command = monthBox.yview)
scrollBar.place(relx = 0.185, rely = 0.25)

#day
scrollBar = tk.Scrollbar(frame2, orient = "vertical")
dayBox = tk.Listbox(frame2, width = 4, exportselection = 0, yscrollcommand = scrollBar.set, selectmode = "single")
#insert list items
for x in range(len(days)):
    dayBox.insert("end", days[x])
    
dayBox.place(relx = 0.25, rely = 0.15)
dayBox.select_set(0)
#insert scrollbar
scrollBar.config(command = dayBox.yview)
scrollBar.place(relx = 0.3, rely = 0.25)

#year
scrollBar = tk.Scrollbar(frame2, orient = "vertical")
yearBox = tk.Listbox(frame2, width = 6, exportselection = 0, yscrollcommand = scrollBar.set, selectmode = "single")
#insert list items
for x in range(len(year)):
    yearBox.insert("end", year[x])
    
yearBox.place(relx = 0.38, rely = 0.15)
yearBox.select_set(0)
#insert scrollbar
scrollBar.config(command = yearBox.yview)
scrollBar.place(relx = 0.45, rely = 0.25)

#hour
scrollBar = tk.Scrollbar(frame2, orient = "vertical")
hourBox = tk.Listbox(frame2, width = 4, exportselection = 0, yscrollcommand = scrollBar.set, selectmode = "single")
#insert list items
for x in range(len(hours)):
    hourBox.insert("end", hours[x])
    
hourBox.place(relx = 0.52, rely = 0.15)
hourBox.select_set(0)
#insert scrollbar
scrollBar.config(command = hourBox.yview)
scrollBar.place(relx = 0.57, rely = 0.25)

#minute
scrollBar = tk.Scrollbar(frame2, orient = "vertical")
minuteBox = tk.Listbox(frame2, width = 4, exportselection = 0, yscrollcommand = scrollBar.set, selectmode = "single")
#insert list items
for x in range(len(minutes)):
    minuteBox.insert("end", minutes[x])
    
minuteBox.place(relx = 0.65, rely = 0.15)
minuteBox.select_set(0)
#insert scrollbar
scrollBar.config(command = minuteBox.yview)
scrollBar.place(relx = 0.7, rely = 0.25)

#second
scrollBar = tk.Scrollbar(frame2, orient = "vertical")
secondBox = tk.Listbox(frame2, width = 4, exportselection = 0, yscrollcommand = scrollBar.set, selectmode = "single")
#insert list items
for x in range(len(seconds)):
    secondBox.insert("end", seconds[x])
    
secondBox.place(relx = 0.8, rely = 0.15)
secondBox.select_set(0)
#insert scrollbar
scrollBar.config(command = secondBox.yview)
scrollBar.place(relx = 0.85, rely = 0.25)

#Keeps track of interaction
screen.mainloop()
