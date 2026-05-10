import tkinter as tk

root = tk.Tk()
root.title("Modern Python Calculator")
root.geometry("360x520")
root.config(bg="#111111")
root.resizable(False, False)

expression = ""

def press(value):
    global expression
    expression += str(value)
    display_var.set(expression)

def clear():
    global expression
    expression = ""
    display_var.set("0")

def calculate():
    global expression
    try:
        result = str(eval(expression))
        display_var.set(result)
        expression = result
    except:
        display_var.set("Error")
        expression = ""

display_var = tk.StringVar()
display_var.set("0")

display = tk.Label(
    root,
    textvariable=display_var,
    font=("Arial", 32, "bold"),
    bg="#111111",
    fg="white",
    anchor="e",
    padx=20,
    pady=30
)
display.pack(fill="both")

button_frame = tk.Frame(root, bg="#111111")
button_frame.pack()

buttons = [
    ["C", "/", "*", "-"],
    ["7", "8", "9", "+"],
    ["4", "5", "6", "."],
    ["1", "2", "3", "="],
    ["0"]
]

def create_button(text, row, col):
    if text == "C":
        bg_color = "#a5a5a5"
        fg_color = "black"
        command = clear
    elif text in ["/", "*", "-", "+", "="]:
        bg_color = "#ff9500"
        fg_color = "white"
        command = calculate if text == "=" else lambda value=text: press(value)
    else:
        bg_color = "#333333"
        fg_color = "white"
        command = lambda value=text: press(value)

    btn = tk.Button(
        button_frame,
        text=text,
        font=("Arial", 20, "bold"),
        width=4,
        height=2,
        bg=bg_color,
        fg=fg_color,
        bd=0,
        activebackground="#555555",
        activeforeground="white",
        command=command
    )
    btn.grid(row=row, column=col, padx=8, pady=8)

for row_index, row in enumerate(buttons):
    for col_index, text in enumerate(row):
        if text == "0":
            btn = tk.Button(
                button_frame,
                text="0",
                font=("Arial", 20, "bold"),
                width=18,
                height=2,
                bg="#333333",
                fg="white",
                bd=0,
                activebackground="#555555",
                activeforeground="white",
                command=lambda: press("0")
            )
            btn.grid(row=row_index, column=0, columnspan=4, padx=8, pady=8)
        else:
            create_button(text, row_index, col_index)

root.mainloop()