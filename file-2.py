import tkinter as tk
from tkinter import messagebox
root = tk.Tk()
root.geometry("200x200")
root.title("Virus Sanning")

def msg():
    messagebox.showwarning("Alert!", "Stop Virus Found!")
button = tk.Button(root, text= "scan for virus", command= msg)
button.pack(pady= 25)
root.mainloop()