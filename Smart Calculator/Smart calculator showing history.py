import tkinter as tk
from tkinter import ttk
import math

THEME_BG = "#1e1e24"       
THEME_TEXT = "#f4f4f9"     
ACCENT_COLOR = "#ff9f1c"   
SCREEN_BG = "#0f0f11"      
BUTTON_BG = "#2a2a35"      

MATH_MAPPING = {
    "sin": "math.sin(", "cos": "math.cos(", "tan": "math.tan(",
    "π": "math.pi",     "e": "math.e",          "√": "math.sqrt(",
    "x²": "**2",        "^": "**",              "log": "math.log10(",
    "×": "*",           "÷": "/"
}

current_expression = ""

def append_to_expression(value):
    global current_expression
    resolved_value = MATH_MAPPING.get(value, str(value))
    
    if current_expression == "" and resolved_value in ["*", "/", "**", "**2"]:
        current_expression = "0"
        
    current_expression += resolved_value
    display_variable.set(current_expression)

def evaluate_expression():
    global current_expression
    if not current_expression:
        return
        
    try:
        result = eval(current_expression)
        display_friendly = current_expression
        for symbol, math_code in MATH_MAPPING.items():
            display_friendly = display_friendly.replace(math_code, symbol)
            
        display_variable.set(str(result))
        history_log.insert(0, f" {display_friendly} = {result}")
        current_expression = str(result)
        
    except ZeroDivisionError:
        display_variable.set("Cannot divide by zero")
        current_expression = ""
    except Exception:
        display_variable.set("Invalid Expression")
        current_expression = ""

def reset_calculator():
    global current_expression
    current_expression = ""
    display_variable.set("0")

def clear_history_log():
    history_log.delete(0, tk.END)

def run_temperature_conversion():
    try:
        source_value = float(temp_entry.get())
        from_unit = temp_from_select.get()
        to_unit = temp_to_select.get()
        
        if from_unit == "Celsius":    celsius = source_value
        elif from_unit == "Fahrenheit": celsius = (source_value - 32) * 5/9
        elif from_unit == "Kelvin":     celsius = source_value - 273.15
        
        if to_unit == "Celsius":     final_result = celsius
        elif to_unit == "Fahrenheit": final_result = (celsius * 9/5) + 32
        elif to_unit == "Kelvin":     final_result = celsius + 273.15
        
        temp_result.config(text=f"{final_result:.2f} {to_unit}")
    except ValueError:
        temp_result.config(text="Please enter a valid number")

def run_currency_conversion():
    try:
        amount = float(currency_entry.get())
        from_currency = currency_from_select.get()
        to_currency = currency_to_select.get()
        
        exchange_rates = {"USD": 1.0, "EUR": 0.92, "GBP": 0.78, "INR": 83.5, "JPY": 155.0}
        
        amount_in_usd = amount / exchange_rates[from_currency]
        final_result = amount_in_usd * exchange_rates[to_currency]
        
        currency_result.config(text=f"{final_result:.2f} {to_currency}")
    except ValueError:
        currency_result.config(text="Please enter a valid amount")

app = tk.Tk()
app.title("Smart Workspace: Calculator & Converter")
app.geometry("700x550")
app.configure(bg=THEME_BG)

tab_style = ttk.Style()
tab_style.theme_use('default')
tab_style.configure('TNotebook', background=THEME_BG, padding=2)
tab_style.configure('TNotebook.Tab', background="#333344", foreground="white", padding=[15, 6], font=("Arial", 10, "bold"))
tab_style.map('TNotebook.Tab', background=[('selected', SCREEN_BG)], foreground=[('selected', 'white')])

notebook = ttk.Notebook(app)
notebook.pack(fill="both", expand=True)

calc_tab = tk.Frame(notebook, bg=THEME_BG)
notebook.add(calc_tab, text=" Calculator ")

display_variable = tk.StringVar(value="0")

screen = tk.Label(
    calc_tab, textvariable=display_variable, font=("Arial", 24),
    anchor="e", bg=SCREEN_BG, fg=THEME_TEXT, padx=15, pady=20
)
screen.pack(fill="x", padx=15, pady=15)

workspace_frame = tk.Frame(calc_tab, bg=THEME_BG)
workspace_frame.pack(fill="both", expand=True, padx=15, pady=5)

keyboard_container = tk.Frame(workspace_frame, bg=THEME_BG)
keyboard_container.pack(side="left", fill="both", expand=True)

history_container = tk.Frame(workspace_frame, bg="#252530", padx=10, pady=10)
history_container.pack(side="right", fill="both", padx=(15, 0))

tk.Label(history_container, text="History Log", bg="#252530", fg=THEME_TEXT, font=("Arial", 11, "bold")).pack()
history_log = tk.Listbox(history_container, width=25, bg=SCREEN_BG, fg="lightgreen", bd=0, font=("Arial", 10))
history_log.pack(fill="both", expand=True, pady=8)

tk.Button(history_container, text="Clear Log", command=clear_history_log, bg="#444455", fg="white", bd=0, pady=4).pack(fill="x")

for row_idx in range(6): keyboard_container.rowconfigure(row_idx, weight=1)
for col_idx in range(5): keyboard_container.columnconfigure(col_idx, weight=1)

button_layout = [
    ("sin", 0, 0), ("cos", 0, 1), ("tan", 0, 2), ("π", 0, 3),   ("e", 0, 4),
    ("√", 1, 0),   ("x²", 1, 1),  ("^", 1, 2),   ("log", 1, 3), ("C", 1, 4),
    ("7", 2, 0),   ("8", 2, 1),   ("9", 2, 2),   ("(", 2, 3),   (")", 2, 4),
    ("4", 3, 0),   ("5", 3, 1),   ("6", 3, 2),   ("×", 3, 3),   ("÷", 3, 4),
    ("1", 4, 0),   ("2", 4, 1),   ("3", 4, 2),   ("+", 4, 3),   ("-", 4, 4),
    ("0", 5, 0),   (".", 5, 1),   ("=", 5, 2)
]

for label, row, col in button_layout:
    if label == "C":
        action = reset_calculator
        bg_color, fg_color = "#e63946", "white"
    elif label == "=":
        action = evaluate_expression
        bg_color, fg_color = ACCENT_COLOR, "white"
    else:
        action = lambda label_text=label: append_to_expression(label_text)
        bg_color, fg_color = BUTTON_BG, THEME_TEXT

    btn = tk.Button(keyboard_container, text=label, font=("Arial", 12, "bold" if label.isalpha() or label == "=" else "normal"), 
                    command=action, bg=bg_color, fg=fg_color, bd=0, activebackground=THEME_TEXT)
    
    if label == "=":
        btn.grid(row=row, column=col, columnspan=3, sticky="nsew", padx=3, pady=3)
    else:
        btn.grid(row=row, column=col, sticky="nsew", padx=3, pady=3)

converter_tab = tk.Frame(notebook, bg=THEME_BG, padx=25, pady=25)
notebook.add(converter_tab, text=" Converters ")

temp_card = tk.LabelFrame(converter_tab, text=" Temperature Converter ", bg=THEME_BG, fg=THEME_TEXT, font=("Arial", 12, "bold"), padx=15, pady=15)
temp_card.pack(fill="x", pady=(0, 25))

temp_entry = tk.Entry(temp_card, font=("Arial", 12), width=10, bg=SCREEN_BG, fg=THEME_TEXT, insertbackground="white")
temp_entry.grid(row=0, column=0, padx=5, pady=5)

temp_from_select = ttk.Combobox(temp_card, values=["Celsius", "Fahrenheit", "Kelvin"], width=12, state="readonly")
temp_from_select.set("Celsius")
temp_from_select.grid(row=0, column=1, padx=5, pady=5)

tk.Label(temp_card, text="➜", bg=THEME_BG, fg=THEME_TEXT, font=("Arial", 12)).grid(row=0, column=2, padx=5, pady=5)

temp_to_select = ttk.Combobox(temp_card, values=["Celsius", "Fahrenheit", "Kelvin"], width=12, state="readonly")
temp_to_select.set("Fahrenheit")
temp_to_select.grid(row=0, column=3, padx=5, pady=5)

tk.Button(temp_card, text="Convert", command=run_temperature_conversion, bg=BUTTON_BG, fg=THEME_TEXT, bd=0, padx=10).grid(row=0, column=4, padx=10, pady=5)
temp_result = tk.Label(temp_card, text="--", bg=THEME_BG, fg="lightgreen", font=("Arial", 12, "bold"))
temp_result.grid(row=0, column=5, padx=10, pady=5)

currency_card = tk.LabelFrame(converter_tab, text=" Currency Converter ", bg=THEME_BG, fg=THEME_TEXT, font=("Arial", 12, "bold"), padx=15, pady=15)
currency_card.pack(fill="x")

currency_entry = tk.Entry(currency_card, font=("Arial", 12), width=10, bg=SCREEN_BG, fg=THEME_TEXT, insertbackground="white")
currency_entry.grid(row=0, column=0, padx=5, pady=5)

currency_from_select = ttk.Combobox(currency_card, values=["USD", "EUR", "GBP", "INR", "JPY"], width=12, state="readonly")
currency_from_select.set("USD")
currency_from_select.grid(row=0, column=1, padx=5, pady=5)

tk.Label(currency_card, text="➜", bg=THEME_BG, fg=THEME_TEXT, font=("Arial", 12)).grid(row=0, column=2, padx=5, pady=5)

currency_to_select = ttk.Combobox(currency_card, values=["USD", "EUR", "GBP", "INR", "JPY"], width=12, state="readonly")
currency_to_select.set("EUR")
currency_to_select.grid(row=0, column=3, padx=5, pady=5)

tk.Button(currency_card, text="Convert", command=run_currency_conversion, bg=BUTTON_BG, fg=THEME_TEXT, bd=0, padx=10).grid(row=0, column=4, padx=10, pady=5)
currency_result = tk.Label(currency_card, text="--", bg=THEME_BG, fg="lightgreen", font=("Arial", 12, "bold"))
currency_result.grid(row=0, column=5, padx=10, pady=5)

app.mainloop()
