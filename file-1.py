import tkinter as tk
root = tk.Tk()
root.geometry("100x100")
root.title("Event Handler")
def handle_keypress(event):
    print(event.char)
root.bind("<Key>", handle_keypress)

button = tk.Button(root, text = "click me!")
button.pack(pady = 20)

root.mainloop()