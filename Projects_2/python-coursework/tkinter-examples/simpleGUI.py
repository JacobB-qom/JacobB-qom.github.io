from tkinter import *  # contains the classes for creating GUI's. the TK class creates a window for holding GUI widgets

window = Tk()  # instance of a window

# create a label.
# label is part of the widget class for creating a label
label = Label(window, text="Welcome to Python")

# create a button.
# button is part of the widget class for creating a button
button = Button(window, text="Click Me")

# display the label in the window
# pack manager packs the widget in the window row by row
label.pack()

# display the button in the window
button.pack()

# Tkinter GUI program listens and processes events in a continuous loop (mouse clicks/ key presses)
# stops when you close the main window
window.mainloop()

