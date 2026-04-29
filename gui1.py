import tkinter as tk
root =tK.Tk()
root.title("my app")
root.geometry("300x200")

label = tk.label(root,text="hellow,tkinter!")
label.pack(paddy=20)

button=tk.button(root,text="exit",command=root.destroy)
button.pack()
root.mainloop()