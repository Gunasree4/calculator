import tkinter as tk
from tkinter import messagebox
import math

window = tk.Tk()
window.title("Advanced Calculator")
window.geometry("350x450")
window.resizable(False, False)

entry = tk.Entry(window, width=25, font=('Arial', 18), borderwidth=2, relief="sunken")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10, ipady=5)

def myclick(number):
    entry.insert(tk.END, number)

def clear():
    entry.delete(0, tk.END)

def backspace():
    entry.delete(len(entry.get())-1, tk.END)

def equal():
    try:
        y = str(eval(entry.get()))
        entry.delete(0, tk.END)
        entry.insert(0, y)
    except ZeroDivisionError:
        messagebox.showinfo("Error", "Cannot divide by zero")
    except:
        messagebox.showinfo("Error", "Syntax Error")

def square_root():
    try:
        x = float(entry.get())
        y = str(math.sqrt(x))
        entry.delete(0, tk.END)
        entry.insert(0, y)
    except:
        messagebox.showinfo("Error", "Invalid Input")

def percentage():
    try:
        x = float(entry.get())
        y = str(x / 100)
        entry.delete(0, tk.END)
        entry.insert(0, y)
    except:
        messagebox.showinfo("Error", "Invalid Input")

def sin():
    try:
        x = float(entry.get())
        y = str(math.sin(math.radians(x)))
        entry.delete(0, tk.END)
        entry.insert(0, y)
    except:
        messagebox.showinfo("Error", "Invalid Input")

def cos():
    try:
        x = float(entry.get())
        y = str(math.cos(math.radians(x)))
        entry.delete(0, tk.END)
        entry.insert(0, y)
    except:
        messagebox.showinfo("Error", "Invalid Input")

def tan():
    try:
        x = float(entry.get())
        y = str(math.tan(math.radians(x)))
        entry.delete(0, tk.END)
        entry.insert(0, y)
    except:
        messagebox.showinfo("Error", "Invalid Input")

def power():
    try:
        x = float(entry.get())
        y = str(x ** 2)
        entry.delete(0, tk.END)
        entry.insert(0, y)
    except:
        messagebox.showinfo("Error", "Invalid Input")

def factorial():
    try:
        x = int(entry.get())
        if x < 0:
            raise ValueError
        y = str(math.factorial(x))
        entry.delete(0, tk.END)
        entry.insert(0, y)
    except:
        messagebox.showinfo("Error", "Invalid Input")

def log():
    try:
        x = float(entry.get())
        y = str(math.log10(x))
        entry.delete(0, tk.END)
        entry.insert(0, y)
    except:
        messagebox.showinfo("Error", "Invalid Input")

def exp():
    try:
        x = float(entry.get())
        y = str(math.exp(x))
        entry.delete(0, tk.END)
        entry.insert(0, y)
    except:
        messagebox.showinfo("Error", "Invalid Input")

buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,1), ('.',4,0), ('+',4,2), ('=',4,3),
    ('C',5,0), ('⌫',5,1), ('%',5,2), ('√',5,3),
    ('sin',6,0), ('cos',6,1), ('tan',6,2), ('x²',6,3),
    ('x!',7,0), ('log',7,1), ('exp',7,2)
]

for (text, row, col) in buttons:
    if text == '=':
        b = tk.Button(window, text=text, width=5, height=2, command=equal, bg='pink')
    elif text == 'C':
        b = tk.Button(window, text=text, width=5, height=2, command=clear, bg='lightblue')
    elif text == '⌫':
        b = tk.Button(window, text=text, width=5, height=2, command=backspace)
    elif text == '√':
        b = tk.Button(window, text=text, width=5, height=2, command=square_root)
    elif text == '%':
        b = tk.Button(window, text=text, width=5, height=2, command=percentage)
    elif text == 'sin':
        b = tk.Button(window, text=text, width=5, height=2, command=sin)
    elif text == 'cos':
        b = tk.Button(window, text=text, width=5, height=2, command=cos)
    elif text == 'tan':
        b = tk.Button(window, text=text, width=5, height=2, command=tan)
    elif text == 'x²':
        b = tk.Button(window, text=text, width=5, height=2, command=power)
    elif text == 'x!':
        b = tk.Button(window, text=text, width=5, height=2, command=factorial)
    elif text == 'log':
        b = tk.Button(window, text=text, width=5, height=2, command=log)
    elif text == 'exp':
        b = tk.Button(window, text=text, width=5, height=2, command=exp)
    else:
        b = tk.Button(window, text=text, width=5, height=2, command=lambda t=text: myclick(t))
    b.grid(row=row, column=col, padx=3, pady=3)

def key_press(event):
    if event.char.isdigit() or event.char in "+-*/.%":
        entry.insert(tk.END, event.char)
    elif event.keysym == "Return":
        equal()
    elif event.keysym == "BackSpace":
        backspace()
    elif event.keysym == "Escape":
        clear()

window.bind("<Key>", key_press)

window.mainloop()



