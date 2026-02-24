# use Tkinter to reverse a string
from tkinter import *
# create a class to reverse the text
class TextReverser:
    def __init__(self):
        # establish a window
        window = Tk()
        window.title("Reverse")

        # create widgets
        self.visibleMessage = StringVar() # object type
        # call set to give the string an initial value
        self.visibleMessage.set("Hello...it's me.")
        # create a label widget through the textvariable parameter
        # connecting the message to the label
        # the first parameter is the window variable
        # this assigns window as the parent
        # this does not assign where they are displayed
        textLabel = Label(window, textvariable=self.visibleMessage, font=("Arial", 32))
        # reverse the checkbox widget
        # IntVar object to track the state that it is in
        self.reverseState = IntVar()
        # create a checkbutton widget
        reverseButton = Checkbutton(window, text="Reverse Text", font=("Arial",32),
                                    variable=self.reverseState, command=self.updateText)
        # add controls in order to the window
        textLabel.pack()
        reverseButton.pack()

        window.mainloop()

    def updateText(self):
        if self.reverseState.get() == 1:
            self.visibleMessage.set(".em s'tI...olleH")
        else:
            self.visibleMessage.set("Hello...It's me.")

TextReverser()
