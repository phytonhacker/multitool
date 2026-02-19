import tkinter as tk
root = tk.Tk()
root.attributes('-fullscreen', True)
root.attributes('-topmost', True)
tk.Label(root, text="LOCKED", font=('Arial', 80), fg='red', bg='black').pack(expand=True)
root.mainloop()