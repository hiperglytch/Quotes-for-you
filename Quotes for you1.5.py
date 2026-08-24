import random
import tkinter as tk
import os
import ctypes

root = tk.Tk() 
root.title("Quotes for you")
root.geometry("550x300") 
root.configure(bg="#ffcbf4")
root.option_add("*Foreground", "#000000")
bg_color = "#ffcbf4"
bt_color = "#dbdbdb"
text_color = "#000000"
w_color = "#FF0000"

quote_there = False
quote_text = ""

script_dir = os.path.dirname(os.path.abspath(__file__))
font_path = os.path.join(script_dir, "fonts", "Caveat-Regular.ttf")

try:
    if os.name == 'nt':
        ctypes.windll.gdi32.AddFontResourceExW(font_path, 0x10, 0)
    FONT_NAME = "Caveat"
except Exception:
    FONT_NAME = "Arial"

icon_path = os.path.join(script_dir, "favicon.png")
try:
    icon_img = tk.PhotoImage(file=icon_path)
    root.iconphoto(True, icon_img)
except Exception:
    pass

copy_paste_button = tk.PhotoImage(file=os.path.join(script_dir, "copy-paste-icon.png"))
copy_paste_dark_button = tk.PhotoImage(file=os.path.join(script_dir, "copy-paste-dark.png"))

limit_maximum = 22
limit_minimum = 0

words = [
    "The", "Money", "Fool", "A", "An", "Person", "Mood", "Is", 
    "Quick", "Quickly", "Separated", "Answer", "Not", 
    "Violence", "Student", "Has", "Become", "Live", 
    "Laugh", "Love", "Master", "Kill", "Octopus", "Be", 
    "Teacher", "Target", "Bad", "Feelings", "Teach", "Enjoy",
    "Go", "Don't", "Know", "When", "Assassonate", "Quitting", "Quit"
]

is_updating = False

current_font = FONT_NAME 

def toggle_font():
    global current_font
    
    if current_font == FONT_NAME and FONT_NAME != "Arial":
        current_font = "Arial"
    else:
        current_font = FONT_NAME
    
    quote_label.config(font=(current_font, 18))
    warning_label.config(font=(current_font, 12))
    entry.config(font=(current_font, 14))
    button.config(font=(current_font, 14))
    font_button.config(font=(current_font, 10))
    theme_button.config(font=(current_font, 10))

font_button = tk.Button(root, text="Toggle Font", command=toggle_font, font=(FONT_NAME, 10))
font_button.pack(pady=2)

is_dark_mode = False

def toggle_theme():
    global is_dark_mode, bg_color, bt_color, text_color, w_color
    is_dark_mode = not is_dark_mode
    if is_dark_mode:
        root.configure(bg="#38072d")
        root.option_add("*Foreground", "#ffffff")
        bg_color = "#38072d"
        bt_color = "#363636"
        text_color = "#ffffff"
        w_color = "#830000"
        copy_button.config(image=copy_paste_dark_button, bg=bt_color)
    else:
        root.configure(bg="#ffcbf4")
        root.option_add("*Foreground", "#000000")
        bg_color = "#ffcbf4"
        bt_color = "#dbdbdb"
        text_color = "#000000"
        w_color = "#FF0000"
        copy_button.config(image=copy_paste_button, bg=bt_color)
    
    quote_label.config(bg=bg_color, fg=text_color)
    warning_label.config(bg=bg_color, fg=w_color)
    entry.config(bg=bt_color, fg=text_color)
    button.config(bg=bt_color, fg=text_color)
    font_button.config(bg=bt_color, fg=text_color)
    theme_button.config(bg=bt_color, fg=text_color)

theme_button = tk.Button(root, text="Light/Dark mode", command=toggle_theme, font=(FONT_NAME, 10))
theme_button.pack(pady=2)
theme_button.place(relx=0.0, rely=0.7, anchor="w")

def check_input(*args):
    global is_updating
    if is_updating:
        return
        
    user_input = entry_var.get()
    if not user_input:
        warning_label.config(text="")
        return

    if not user_input.isdigit():
        warning_label.config(text="no letters")
        is_updating = True
        entry_var.set(str(limit_minimum))
        is_updating = False
        return

    val = int(user_input)
    if val > limit_maximum:
        warning_label.config(text="can only add in 22 words")
        is_updating = True
        entry_var.set(str(limit_maximum))
        is_updating = False
    elif val < limit_minimum:
        warning_label.config(text="Can only have a minimum of 0 words")
        is_updating = True
        entry_var.set(str(limit_minimum))
        is_updating = False
    else:
        warning_label.config(text="")

def generate_quote():
    global quote_text, quote_there
    try:
        user_input = entry_var.get()
        num_words = int(user_input) if user_input else limit_minimum
            
        if num_words == 0:
            quote_label.config(text='""')
            quote_text = ""
            quote_there = False
            return

        chosen_words = random.choices(words, k=num_words)
        quote_text = " ".join(chosen_words)
        quote_label.config(text='"' + quote_text.capitalize() + '."' if quote_text else '""')
        quote_there = True
    except ValueError:
        pass

quote_label = tk.Label(root, text="", font=(FONT_NAME, 18), wraplength=450, justify="center", bg="#ffcbf4")
quote_label.pack(pady=10)

warning_label = tk.Label(root, text="", font=(FONT_NAME, 12), fg="red", bg="#ffcbf4")
warning_label.pack(pady=2)

entry_var = tk.StringVar()
entry_var.trace_add("write", check_input)

entry = tk.Entry(root, textvariable=entry_var, font=(FONT_NAME, 14))
entry.pack(pady=5)

button = tk.Button(root, text="enter", command=generate_quote, font=(FONT_NAME, 14))
button.pack(pady=5)

def copy_paste():
    global is_updating
    if quote_there:
        root.clipboard_clear()
        root.clipboard_append('"' + quote_text.capitalize() + '."')
    else:
        warning_label.config(text="There is no quote.")
        is_updating = True
        entry_var.set(str(limit_minimum))
        is_updating = False
        return

copy_button = tk.Button(root, image=copy_paste_button, command=copy_paste, bd=0)
copy_button.pack(pady=50)
copy_button.place(relx=0.65, rely=0.67, anchor="w")

root.mainloop()