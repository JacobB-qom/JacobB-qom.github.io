from tkinter import *
# class for processing button clicks


class ProcessButtonEvent:
    def __init__(self):
        # create the window
        window = Tk()
        # create the button
        btOK = Button(window, text="OK", fg="red", command=self.processOK)
        btCancel = Button(window, text="Cancel", bg="yellow", command=self.processCancel)
        # display the buttons
        btOK.pack()
        btCancel.pack()

        # create an event loop
        window.mainloop()
    # methods for pressing ok and cancel

    def processOK(self):
        print("OK button was clicked")

    def processCancel(self):
        print("Cancel button was clicked")


ProcessButtonEvent()

