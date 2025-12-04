import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.scrolledtext import ScrolledText
import random
from collections import Counter
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


def generate():
    try:
        n = int(entry_n.get())
        vmin = int(entry_min.get())
        vmax = int(entry_max.get())
    except:
        messagebox.showerror("Chyba", "N, MIN, MAX musia byť celé čísla.")
        return

    if n <= 0 or vmin > vmax:
        messagebox.showerror("Chyba", "Skontrolujte N > 0 a MIN <= MAX.")
        return

    values = [random.randint(vmin, vmax) for _ in range(n)]

    ax.clear()
    ax.set_title("Pôvodné hodnoty")
    ax.set_xlabel("Index")
    ax.set_ylabel("Hodnota")
    ax.plot(range(1, n+1), values, marker="o", markersize=3, linestyle="-")
    canvas.draw()

    sorted_vals = sorted(values)

    freq = Counter(sorted_vals)

    output.delete("1.0", tk.END)
    output.insert(tk.END, f"Zoradené hodnoty:\n{sorted_vals}\n\n")
    output.insert(tk.END, "Frekvencie:\n")
    for val, count in freq.items():
        output.insert(tk.END, f"{val}: {count}\n")


root = tk.Tk()
root.title("Generátor čísel")
root.geometry("900x600")

frame = ttk.Frame(root, padding=10)
frame.pack(fill="x")

ttk.Label(frame, text="N:").grid(row=0, column=0)
entry_n = ttk.Entry(frame, width=10)
entry_n.grid(row=0, column=1, padx=5)

ttk.Label(frame, text="MIN:").grid(row=0, column=2)
entry_min = ttk.Entry(frame, width=10)
entry_min.grid(row=0, column=3, padx=5)

ttk.Label(frame, text="MAX:").grid(row=0, column=4)
entry_max = ttk.Entry(frame, width=10)
entry_max.grid(row=0, column=5, padx=5)

ttk.Button(frame, text="Generovať", command=generate).grid(row=0, column=6, padx=10)

output = ScrolledText(root, width=40, height=30)
output.pack(side="left", fill="both", padx=10, pady=10)

fig = Figure(figsize=(5,4), dpi=100)
ax = fig.add_subplot(111)

canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack(side="right", fill="both", expand=True)

root.mainloop()