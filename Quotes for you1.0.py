import os
import random
import sys
import tkinter as tk

def loadfont(fontpath):
    if sys.platform != "win32":
        return False
    try:
        from ctypes import windll, byref, create_unicode_buffer
        if not os.path.exists(fontpath):
            return False
        path_buf = create_unicode_buffer(fontpath)
        num_fonts = windll.gdi32.AddFontResourceExW(byref(path_buf), 0x10, 0)
        if num_fonts > 0:
            windll.user32.SendMessageTimeoutW(0xFFFF, 0x001D, 0, 0, 0x0002, 100, None)
            return True
        return False
    except Exception:
        return False

root = tk.Tk() 
root.title("Quotes for you")
root.geometry("550x300") 
root.configure(bg="#ffcbf4")



try:
    script_dir = os.path.dirname(os.path.abspath(__file__))
except NameError:
    script_dir = os.getcwd()

icon_path = os.path.join(script_dir, "favicon.png")
if os.path.exists(icon_path):
    try:
        spider_icon = tk.PhotoImage(file=icon_path)
        root.iconphoto(False, spider_icon)
    except Exception:
        pass

font_path = os.path.join(script_dir, "fonts", "Caveat-Regular.ttf")
font_loaded = loadfont(font_path)

FONT_NAME = "Caveat" if font_loaded else "Arial"

limit_maximum = 22
limit_minimum = 0

words = [
    "The", "Money", "Fool", "A", "Person", "Mood", "Is", 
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


font_button = tk.Button(root, text="Toggle Font", command=toggle_font, font=(FONT_NAME, 10))
font_button.pack(pady=2)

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
    try:
        user_input = entry_var.get()
        num_words = int(user_input) if user_input else limit_minimum
            
        if num_words == 0:
            quote_label.config(text='""')
            return

        chosen_words = random.choices(words, k=num_words)
        quote_text = " ".join(chosen_words)
        quote_label.config(text='"' + quote_text.capitalize() + '."' if quote_text else '""')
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

root.mainloop()