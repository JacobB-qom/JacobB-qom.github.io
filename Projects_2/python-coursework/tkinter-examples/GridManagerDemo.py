# grid manager places widgets into the cells of an invisible grid in a container
# you can place a widget in a specified row and column
from tkinter import *

# create window
window = Tk()
window.title("Practice with Grid")
window.geometry("210x180")  # sets starting size of window
# label
label = Label(window, text="Which colors do you like below?")
label.grid(row=0)
# create variables and checkbuttons for the different colors
red_var = IntVar()
Checkbutton(window, width=10, text="red", variable=red_var, bg="red").grid(row=1)

yellow_var = IntVar()
Checkbutton(window, width=10, text="yellow", variable=yellow_var, bg="yellow").grid(row=2)

green_var = IntVar()
Checkbutton(window, width=10, text="green", variable=green_var, bg="green").grid(row=3)

blue_var = IntVar()
Checkbutton(window, width=10, text="blue", variable=blue_var, bg="blue").grid(row=4)


# create a function to track the checked boxes
def display_checked():
    # if the checkbuttons have been toggled, display valye 1, if not checked, display value 0
    red = red_var.get()
    yellow = yellow_var.get()
    green = green_var.get()
    blue = blue_var.get()

    print(f"red: {red}\nyellow: {yellow}\ngreen: {green}\nblue: {blue}\n")


# create a button to check which colors are checked and another one to close
Button(window, text="Tally", command=display_checked).grid(row=5)
Button(window, text="End", command=window.quit).grid(row=6)

window.mainloop()


