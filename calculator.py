import tkinter as tk

# Function to update expression
def press(key):
    entry_var.set(entry_var.get() + str(key))

# Function to evaluate expression
def equalpress():
    try:
        result = str(eval(entry_var.get()))
        entry_var.set(result)
    except:
        entry_var.set("Error")

# Function to clear input
def clear():
    entry_var.set("")

# Create main window
root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")

entry_var = tk.StringVar()

# Entry field
entry = tk.Entry(root, textvariable=entry_var, font=("Arial", 20), bd=10, relief="ridge", justify="right")
entry.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=15)

# Buttons layout
buttons = [
    ("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3),
    ("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3),
    ("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3),
    ("0",4,0), (".",4,1), ("=",4,2), ("+",4,3),
    ("C",5,0)
]

for (text, row, col) in buttons:
    if text == "=":
        btn = tk.Button(root, text=text, padx=20, pady=20, font=("Arial", 15),
                        command=equalpress)
    elif text == "C":
        btn = tk.Button(root, text=text, padx=20, pady=20, font=("Arial", 15),
                        command=clear)
    else:
        btn = tk.Button(root, text=text, padx=20, pady=20, font=("Arial", 15),
                        command=lambda t=text: press(t))
    btn.grid(row=row, column=col, sticky="nsew")

# Make grid expand
for i in range(6):
    root.grid_rowconfigure(i, weight=1)
for j in range(4):
    root.grid_columnconfigure(j, weight=1)

# Run the application
root.mainloop()
