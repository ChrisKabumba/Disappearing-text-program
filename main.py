import tkinter as tk
from tkinter import messagebox
from datetime import datetime

FONT = ("Georgia", 12, "normal")
counter = None

def get_text(): return text.get('1.0', tk.END)

def check_writing(old_text):
    global counter

    new_text = get_text()

    with open("log.txt", "a") as file:
        # Debugging only
        log = f"{datetime.today()} - {counter}\nOld text: {old_text}\nNew text: {new_text}\n"
        file.write(log)
    

    if old_text == new_text:
        messagebox.showerror("Alert", "You have stopped writing. You lose all your text!")
        text.delete("1.0", tk.END )
    

def start_counter(event):
    global counter, unbind_enter

    if unbind_enter:
        window.unbind('<Enter>')

    if counter: window.after_cancel(counter)

    old_text = text.get('1.0', tk.END)

    counter = window.after(5000, check_writing, old_text)
        

window = tk.Tk()

window.title("Writing App")
window.config(width=500)

banner = tk.Label(window, text='Writing app', font=FONT)
banner.pack()

rules = tk.Label(window, text="If you stop writing for 5 seconds, the text in the field will disappear!", font=FONT)
rules_ = tk.Label(window, text="Press any key to start." ,font=FONT)
rules.pack()
rules_.pack()

text = tk.Text(window)
text.pack()



unbind_enter = True
window.bind("<Enter>", start_counter)
text.bind("<Key>", start_counter)

window.mainloop()