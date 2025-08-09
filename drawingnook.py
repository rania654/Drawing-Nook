import tkinter as tk
from tkinter.colorchooser import askcolor

root = tk.Tk()
root.title("Drawing nook")
root.geometry("800x600")
root.configure(bg="#e9e9f0") 

colour = "black"
eraser_on = False
active_button = None
old_x = None
old_y = None
linewidth = None

def setup():
    global linewidth, active_button
    active_button = penbutton
    linewidth = slider.get()
    canvas.bind('<B1-Motion>', paint)
    canvas.bind('<ButtonRelease-1>', reset)

def paint(event):
    global old_x, old_y, linewidth, colour, eraser_on
    linewidth = slider.get()
    pencolour = "white" if eraser_on else colour
    if old_x and old_y:
        canvas.create_line(old_x,old_y,event.x,event.y,width=linewidth,fill=pencolour,capstyle=tk.ROUND)
    old_x = event.x
    old_y = event.y

def activebuttonstyle(button,eraser_mode=False):
    global active_button, eraser_on
    active_button.config(relief=tk.SUNKEN)# SUNKEN, GROOVE, RAISED, SOLID
    button.config(relief=tk.RAISED)
    active_button = button
    eraser_on = eraser_mode

def use_pen():
    activebuttonstyle(penbutton)

def use_marker():
    global linewidth
    linewidth = 10
    activebuttonstyle(markerbutton)

def use_colour():
    global colour, eraser_on
    eraser_on = False
    colour = askcolor(color = colour)[1]
    activebuttonstyle(colorbutton)

def use_eraser():
    activebuttonstyle(eraserbutton, eraser_mode=True)

def reset(event):
    global old_x, old_y
    old_x = None
    old_x = None
    


# --- Custom Menu Handler ---
def show_file_menu(event):
    filemenu.tk_popup(event.x_root, event.y_root)


# Toolbar frame
toolbar = tk.Frame(root, bg="#341d54", pady=8, padx=8)
toolbar.pack(side=tk.TOP, fill=tk.X)

# File menu
file_btn = tk.Button(
    toolbar, text="📁 File ▼",
    bg="#341d54", fg="white", font=("Segoe UI", 10, "bold"),
    activebackground="#4b2e7d", activeforeground="white",
    bd=0
)
file_btn.pack(side=tk.LEFT, padx=6)
file_btn.bind("<Button-1>", show_file_menu)

# --- Custom Drop-down Menu ---
filemenu = tk.Menu(root, tearoff=0, bg="white", fg="#341d54",
                   font=("Segoe UI", 10))
filemenu.add_command(label="Save in app")
filemenu.add_command(label="Save in desktop")
filemenu.add_separator()
filemenu.add_command(label="Print")

# Styling buttons
button_style = {
    "bg": "#4b2e7d", "fg": "white",
    "activebackground": "#593a93", "activeforeground": "white",
    "bd": 0, "font": ("Segoe UI", 10, "bold"),
    "padx": 14, "pady": 6
}

# Tool buttons
penbutton = tk.Button(toolbar, button_style, text="✏️ Pen", command=use_pen)
penbutton.pack(side=tk.LEFT, padx=6)

markerbutton = tk.Button(toolbar, button_style, text="🖍️ Brush", command=use_marker)
markerbutton.pack(side=tk.LEFT, padx=6)

colorbutton = tk.Button(toolbar, button_style, text="🎨 Color", command=use_colour)
colorbutton.pack(side=tk.LEFT, padx=6)

eraserbutton = tk.Button(toolbar, button_style, text="🧽 Eraser", command=use_eraser)
eraserbutton.pack(side=tk.LEFT, padx=6)


# Marker width slider
slider = tk.Scale(toolbar, from_=1, to=20, orient=tk.HORIZONTAL, label="Marker Width", bg="#341d54", fg="white", troughcolor="white", highlightthickness=0, sliderrelief=tk.FLAT, length=140)
slider.set(5)
slider.pack(side=tk.RIGHT, padx=10)

# Canvas
canvas = tk.Canvas(root, bg="white")
canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)


setup()

root.mainloop()
