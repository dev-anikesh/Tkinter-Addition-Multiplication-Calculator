


from tkinter import *

root = Tk()
root.title("Simple Calculator")
root.geometry("300x300")

# Heading
Label(root, text="Simple Calculator",
      font=("Arial", 16, "bold")).pack(pady=10)

# First number
Label(root, text="Enter First Number").pack()
entry1 = Entry(root)
entry1.pack(pady=5)

# Second number
Label(root, text="Enter Second Number").pack()
entry2 = Entry(root)
entry2.pack(pady=5)

# Addition function
def addition():
    a = float(entry1.get())
    b = float(entry2.get())
    result.config(text="Addition = " + str(a + b))

# Multiplication function
def multiplication():
    a = float(entry1.get())
    b = float(entry2.get())
    result.config(text="Multiplication = " + str(a * b))

# Buttons
Button(root, text="Addition",
       command=addition).pack(pady=5)

Button(root, text="Multiply",
       command=multiplication).pack(pady=5)

# Result label
result = Label(root, text="Result will appear here",
               font=("Arial", 12))
result.pack(pady=10)

root.mainloop()
