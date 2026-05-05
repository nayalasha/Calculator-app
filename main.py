import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")

root.configure(bg="#1F51FF")  # dark background






entry = tk.Entry(root, font=("Arial", 20), bd=5, relief="ridge", justify="right")
entry.pack(fill="both", padx=10, pady=10)

def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

buttons = [
    ['7','8','9','/'],
    ['4','5','6','*'],
    ['1','2','3','-'],
    ['0','.','=','+']
]

for row in buttons:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill="both")
    for btn in row:
        if btn == "=":
            action = calculate
        else:
            action = lambda x=btn: click(x)

        b = tk.Button(frame, text=btn, font=("Arial", 18), command=action)
        b.pack(side="left", expand=True, fill="both")

tk.Button(root, text="C", font=("Arial", 18), command=clear).pack(fill="both", padx=10, pady=5)

root.mainloop()

