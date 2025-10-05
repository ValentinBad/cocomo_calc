import tkinter as tk
from tkinter import ttk, messagebox

def calculate():
    try:
        size = float(entry_kloc.get())
        mode = combo_mode.get()

        if mode == "Organic":
            a, b, c, d = 2.4, 1.05, 2.5, 0.38
        elif mode == "Semi-Detached":
            a, b, c, d = 3.0, 1.12, 2.5, 0.35
        elif mode == "Embedded":
            a, b, c, d = 3.6, 1.20, 2.5, 0.32
        else:
            messagebox.showerror("Помилка", "Оберіть тип проєкту")
            return

        effort = a * (size ** b)  # людино-місяці
        time = c * (effort ** d)  # місяці
        staff = effort / time     # людей

        result_var.set(f"Трудомісткість: {effort:.2f} люд.-міс.\n"
                       f"Тривалість: {time:.2f} міс.\n"
                       f"Кількість розробників: {staff:.2f}")
    except ValueError:
        messagebox.showerror("Помилка", "Введіть коректне числове значення KLOC.")

# === GUI ===
root = tk.Tk()
root.title("COCOMO калькулятор (базова модель)")
root.geometry("600x600")
root.resizable(False, False)

frame = ttk.Frame(root, padding=15)
frame.pack(fill=tk.BOTH, expand=True)

ttk.Label(frame, text="Розмір проєкту (KLOC):").pack(anchor="w", pady=5)
entry_kloc = ttk.Entry(frame)
entry_kloc.pack(fill="x", pady=5)

ttk.Label(frame, text="Тип проєкту:").pack(anchor="w", pady=5)
combo_mode = ttk.Combobox(frame, values=["Organic", "Semi-Detached", "Embedded"])
combo_mode.pack(fill="x", pady=5)
combo_mode.current(0)

ttk.Button(frame, text="Розрахувати", command=calculate).pack(pady=10)

result_var = tk.StringVar()
result_label = ttk.Label(frame, textvariable=result_var, justify="left", font=("Arial", 11))
result_label.pack(anchor="w", pady=10)

root.mainloop()
