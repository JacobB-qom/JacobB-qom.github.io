# handling the event listener
from tkinter import *

# callback function (handlers) for clicking ok
# function that in invoked when a binding event occurs


def processOk():
    print("Ok button was clicked")


# callback function for click cancel
def processCancel():
    print("Cancel was clicked")

# callback function for printing messages
def printSelected():
    # change the label text to which one was selected
    if var1.get() == 1 and var2.get() == 0:
        label.config(text="Python is better")
    elif var1.get() == 0 and var2.get() == 1:
        label.config(text="Java is better")
    elif var1.get() == 0 and var2.get() == 0:
        label.config(text="I dont like either")
    else:
        label.config(text="Both are fine")

# create a root window
window = Tk()
# set the title for the window
window.title("Title Area")

# label
label = Label(window, text="empty")
label.pack()
label["font"] = "Arial 22 bold underline"

# checkbox widget
var1 = IntVar()  # the set() and get() methods are used to set and retrieve values
var2 = IntVar()
button1 = Checkbutton(window, text="Python",
                      variable=var1,
                      onvalue=1,
                      offvalue=0,
                      height=2,
                      width=10,
                      command=printSelected)

button2 = Checkbutton(window, text="Java",
                      variable=var2,
                      onvalue=1,
                      offvalue=0,
                      height=2,
                      width=10,
                      command=printSelected)
# display both checkbuttons
button1.pack()
button2.pack()

# invoke the processOk when ok button is clicked
# the fg option specifies the buttons foreground color
# fg default color is black
# the bg option specifies the buttons background color
# bg default color is gray
btOk = Button(window, text="Ok", fg="white", bg="red", command=processOk)
btOk["font"] = "Arial 15 bold"
btOk["bg"] = "blue"
btOk["fg"] = "#66FFFF"
btOk["cursor"] = "circle"
btOk["justify"] = "left"

# invoke the processCancel when the cancel button is clicked
btCancel = Button(window, text="Cancel", fg="yellow", bg="purple", command=processCancel)
btCancel["font"] = "Arial 15 bold"

# display ok and cancel buttons
btOk.pack()
btCancel.pack()
# create a textbox
text = Text(window)
text.pack()
text.insert(END, "Tip\nThe best way to learn Tkinter is to read")
text.insert(END, " these examples will help create your applications")
# create an event loop
window.mainloop()
