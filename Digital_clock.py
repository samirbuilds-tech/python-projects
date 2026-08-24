#             ============= DIGITAL CLOCK ============== 

import time
import tkinter as tk

# ------- USER INPUT ------
title = input("Enter window title: ")
font_name = input("Enter font (e.g Arial, calibri, consolas): ")
font_size = int(input("Enter the font size: "))
text_color = input("Enter text color: ")
bg_color = input("Enter the background colur:  ")
choice = input("Choose time format (12/24): ")

# ---------- TKINTER WINDOW ------------
root =tk.Tk()
root.title(title)
root.geometry("700x250")
root.configure(bg=bg_color)

# ------------- CLOCK FUNCTION --------
def current_time():
    if choice == "12":
        current = time.strftime("%I:%M:%S: %p\n%d/%m/%Y")
    else:
        current = time.strftime("%H:%M:%S:\n%d/%m/%Y")
   
        
    label.config(text = current)
    label.after(1000,current_time)
        
# ------------- LABEL----------------
label = tk.Label(
    root,
    font = (font_name, font_size, "bold"),
    fg=text_color,
    bg=bg_color
)    
label.pack(expand=True)    

# --------------RUN--------------
current_time()
root.mainloop() 
