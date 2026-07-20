from datetime import datetime
import math
import os
import tkinter as tk

HISTORY_FILE = "calculator_history.txt"

app = tk.Tk()
app.title("Scientific Calculator")
app.geometry("650x420")
app.configure(bg="#1e1e24")

current_expression = ""

def load_history():
    """Loads saved history from local storage when the app starts."""
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as file:
            lines = file.readlines()
            for line in reversed(lines):
                history_box.insert(tk.END, line.strip())

def save_to_local_storage(entry):
    """Appends a new calculation entry to the local text file."""
    with open(HISTORY_FILE, "a") as file:
        file.write(entry + "\n")

def press_key(value):
    """Appends the clicked button text to our expression."""
    global current_expression
    current_expression += str(value)
    display_label.config(text=current_expression)

def clear_screen():
    """Resets the calculator display."""
    global current_expression
    current_expression = ""
    display_label.config(text="0")

def clear_history():
    """Clears the history log from UI and local storage."""
    history_box.delete(0, tk.END)
    if os.path.exists(HISTORY_FILE):
        open(HISTORY_FILE, "w").close()  # Clears the text file contents

def sin_deg(x):
    return math.sin(math.radians(x))

def cos_deg(x):
    return math.cos(math.radians(x))

def tan_deg(x):
    return math.tan(math.radians(x))

def calculate():
    """Calculates the result, handles errors, and records timestamped history."""
    global current_expression
    if not current_expression:
        return

    try:
        eval_expr = current_expression
        eval_expr = eval_expr.replace("×", "*")
        eval_expr = eval_expr.replace("÷", "/")
        eval_expr = eval_expr.replace("^", "**")
        eval_expr = eval_expr.replace("π", "math.pi")
        eval_expr = eval_expr.replace("√(", "math.sqrt(")
        eval_expr = eval_expr.replace("sin(", "sin_deg(")
        eval_expr = eval_expr.replace("cos(", "cos_deg(")
        eval_expr = eval_expr.replace("tan(", "tan_deg(")

        raw_result = eval(eval_expr)

        if isinstance(raw_result, float):
            result = round(raw_result, 8)
            if result.is_integer():
                result = int(result)
        else:
            result = raw_result

        timestamp = datetime.now().strftime("%H:%M:%S")

        history_entry = f"[{timestamp}] {current_expression} = {result}"
        history_box.insert(0, history_entry)
        
        # --- LOCAL STORAGE FUNCTION CALL ---
        save_to_local_storage(history_entry)

        display_label.config(text=str(result))
        current_expression = str(result)

    except ZeroDivisionError:
        display_label.config(text="Cannot divide by 0")
        current_expression = ""
    except Exception:
        display_label.config(text="Error")
        current_expression = ""

# --- KEYBOARD BINDING HANDLER ---
def handle_keypress(event):
    """Maps physical keyboard keys to calculator functions."""
    char = event.char
    keysym = event.keysym

    if char in "0123456789.()+-":
        press_key(char)
    elif char in "*xX":
        press_key("×")
    elif char == "/":
        press_key("÷")
    elif char == "^":
        press_key("^")
    elif keysym in ("Return", "KP_Enter"):
        calculate()
    elif keysym == "BackSpace":
        global current_expression
        if current_expression:
            current_expression = current_expression[:-1]
            display_label.config(text=current_expression if current_expression else "0")
    elif keysym in ("Escape", "c", "C"):
        clear_screen()

# Bind all key presses to the handler
app.bind("<Key>", handle_keypress)

# --- UI LAYOUT ---
display_label = tk.Label(
    app,
    text="0",
    font=("Arial", 20),
    anchor="e",
    bg="#0f0f11",
    fg="#f4f4f9",
    padx=15,
    pady=15,
)
display_label.pack(fill="x", padx=10, pady=10)

main_frame = tk.Frame(app, bg="#1e1e24")
main_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))

history_frame = tk.Frame(main_frame, bg="#252530", padx=5, pady=5)
history_frame.pack(side="right", fill="both", padx=(10, 0))

tk.Label(
    history_frame,
    text="History Log",
    bg="#252530",
    fg="white",
    font=("Arial", 10, "bold"),
).pack()

history_box = tk.Listbox(
    history_frame,
    width=26,
    bg="#0f0f11",
    fg="lightgreen",
    bd=0,
    font=("Arial", 9),
)
history_box.pack(fill="both", expand=True, pady=5)

tk.Button(
    history_frame,
    text="Clear History",
    command=clear_history,
    bg="#444455",
    fg="white",
    bd=0,
).pack(fill="x")

button_frame = tk.Frame(main_frame, bg="#1e1e24")
button_frame.pack(side="left", fill="both", expand=True)

for r in range(5):
    button_frame.rowconfigure(r, weight=1)
for c in range(5):
    button_frame.columnconfigure(c, weight=1)

def add_button(text, row, col, command, bg_color="#2a2a35", fg_color="#f4f4f9"):
    btn = tk.Button(
        button_frame,
        text=text,
        font=("Arial", 11),
        bg=bg_color,
        fg=fg_color,
        bd=0,
        command=command,
    )
    btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

add_button("sin", 0, 0, lambda: press_key("sin("))
add_button("cos", 0, 1, lambda: press_key("cos("))
add_button("tan", 0, 2, lambda: press_key("tan("))
add_button("√", 0, 3, lambda: press_key("√("))
add_button("C", 0, 4, clear_screen, bg_color="#e63946")

add_button("7", 1, 0, lambda: press_key("7"))
add_button("8", 1, 1, lambda: press_key("8"))
add_button("9", 1, 2, lambda: press_key("9"))
add_button("(", 1, 3, lambda: press_key("("))
add_button(")", 1, 4, lambda: press_key(")"))

add_button("4", 2, 0, lambda: press_key("4"))
add_button("5", 2, 1, lambda: press_key("5"))
add_button("6", 2, 2, lambda: press_key("6"))
add_button("×", 2, 3, lambda: press_key("×"))
add_button("÷", 2, 4, lambda: press_key("÷"))

add_button("1", 3, 0, lambda: press_key("1"))
add_button("2", 3, 1, lambda: press_key("2"))
add_button("3", 3, 2, lambda: press_key("3"))
add_button("+", 3, 3, lambda: press_key("+"))
add_button("-", 3, 4, lambda: press_key("-"))

add_button("0", 4, 0, lambda: press_key("0"))
add_button(".", 4, 1, lambda: press_key("."))
add_button("^", 4, 2, lambda: press_key("^"))
add_button("π", 4, 3, lambda: press_key("π"))
add_button("=", 4, 4, calculate, bg_color="#ff9f1c")

# Load existing history on startup
load_history()

app.mainloop()
