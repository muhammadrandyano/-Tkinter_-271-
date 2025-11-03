import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Contoh Program")

def tampilkan_pesan():
    messagebox.showinfo("Pesan", "Hello World!")

tombol = tk.Button(root, text="Klik Saya", command=tampilkan_pesan)
tombol.pack(pady=20)

root.mainloop()

import tkinter as tk

top = tk.Tk()
top.title("Canvas dengan Arc")  # Tambahkan title
C = tk.Canvas(top, bg="blue", height=250, width=300)
coord = 10, 50, 240, 210
arc = C.create_arc(coord, start=0, extent=150, fill="red")
C.pack()
top.mainloop()

import tkinter as tk

root = tk.Tk()
root.title("Simple Checkbuttons")

C1 = tk.Checkbutton(root, text="Music")
C2 = tk.Checkbutton(root, text="Video")

C1.pack(pady=5)
C2.pack(pady=5)

root.mainloop()

import tkinter as tk

window = tk.Tk()

tk.Label(window, text="Nama User").pack()
tk.Entry(window).pack()
tk.Button(window, text="OK").pack()

window.mainloop()

import tkinter as tk

root = tk.Tk()

# Tombol di atas
tk.Button(root, text="Red", fg="red").pack(side="left")
tk.Button(root, text="Brown", fg="brown").pack(side="left") 
tk.Button(root, text="Blue", fg="blue").pack(side="left")

# Tombol di bawah
tk.Button(root, text="Black", fg="black").pack(side="bottom")

root.mainloop()

import tkinter as tk

root = tk.Tk()
label = tk.Label(root, text="Hey!? How are you doing?", relief="raised")
label.pack()
root.mainloop()

import tkinter as tk
root = tk.Tk()
lb = tk.Listbox(root)
for bahasa in ["Python", "Perl", "C", "PHP", "JSP", "Ruby"]:
    lb.insert(tk.END, bahasa)
lb.pack()
root.mainloop()
