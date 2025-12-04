from tkinter import *
from tkinter.ttk import *
import time
window = Tk()
window.geometry("600x600")
window.title("Template")

progress = Progressbar(window, orient = HORIZONTAL, length = 300)

def bar():
    progress["value"] = 20
    window.update_idletasks()
    time.sleep(2)

    progress["value"] = 40
    window.update_idletasks()
    time.sleep(2)

    progress["value"] = 60
    window.update_idletasks()
    time.sleep(2)

    progress["value"] = 80
    window.update_idletasks()
    time.sleep(2)

    progress["value"] = 100
    window.update_idletasks()
    time.sleep(2)

progress.place(x = 100, y = 100)
button1 = Button(window, text = "start", command = bar)
button1.place(x = 100, y = 120)

window.mainloop()