import tkinter as tk

def onbutton_click():
    label.config(text= "Button clicked")

def onkeypress(event):
    label.config(text= f"key pressed {event.char}")

root = tk.Tk()
root.geometry("300x200")
root.title("event handling")
label = tk.Label(root, text= "press key or click a button", font = ("Cursive", 18))
label.pack(pady = 20)

button = tk.Button(root, text="click me", command=onbutton_click)
button.pack(pady= 20)
root.bind("<Key>", onkeypress)
root.mainloop()