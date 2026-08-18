from pathlib import Path
import tkinter as tk
from tkinter import filedialog, ttk


def handle_file(mode):
    dialog = (
        filedialog.askopenfilename
        if mode == "open"
        else filedialog.asksaveasfilename
    )
    if path := dialog(
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    ):
        p = Path(path)
        if mode == "open":
            txt.delete("1.0", tk.END)
            txt.insert(tk.END, p.read_text(encoding="utf-8"))
        else:
            p.write_text(txt.get("1.0", tk.END), encoding="utf-8")
        root.title(f"Almdrasa Editor - {p.name}")


root = tk.Tk()
root.title("Almdrasa Text Editor")
root.geometry("800x500")
root.configure(bg="#1E1E2E")

# Sidebar
sidebar = tk.Frame(root, bg="#181825", padx=10, pady=10)
sidebar.pack(side=tk.LEFT, fill=tk.Y)

for btn_text, mode in [("Open File", "open"), ("Save As", "save")]:
    tk.Button(
        sidebar,
        text=btn_text,
        bg="#313244",
        fg="#CDD6F4",
        bd=0,
        padx=10,
        pady=5,
        command=lambda m=mode: handle_file(m),
    ).pack(fill=tk.X, pady=4)

# Text Editor
txt = tk.Text(
    root,
    bg="#1E1E2E",
    fg="#CDD6F4",
    insertbackground="#89B4FA",
    font=("Consolas", 11),
    bd=0,
    padx=10,
    pady=10,
    undo=True,
)
txt.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH)

root.bind("<Control-o>", lambda e: handle_file("open"))
root.bind("<Control-s>", lambda e: handle_file("save"))

root.mainloop()