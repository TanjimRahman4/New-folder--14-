from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Virus detacted")
root.geometry("200x200")

def msg():
    messagebox.showwarning("Warning", "Virus Detacted")

button = Button(root, text="Scan for virus", command=msg)
button.place(x= 40, y=80)

root.mainloop()