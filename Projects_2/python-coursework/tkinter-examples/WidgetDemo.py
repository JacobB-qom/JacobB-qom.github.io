from tkinter import *


class WidgetDemo:
    def __init__(self):
        window = Tk()
        window.title("Widget Demo")

        # add a button, check button, and radio button to frame1
        frame1 = Frame(window)
        frame1.pack()

        self.v1 = IntVar()  # bound with cbtBold
        cbtBold = Checkbutton(frame1, text="Bold",
                              variable=self.v1,
                              command=self.processCheckButton)

        self.v2 = IntVar()  # bound with radio button red
        rbRed = Radiobutton(frame1, text="Red",
                            bg="red",
                            variable=self.v2,
                            value=1,
                            command=self.processRadioButton)
        rbYellow = Radiobutton(frame1, text="Yellow",
                               bg="yellow",
                               variable=self.v2,
                               value=2,
                               command=self.processRadioButton)
        # the grid (geometry manager) is used nto place the checkbox
        # and radio buttons into frame1
        # the three widgets are placed in the same row in different columns
        cbtBold.grid(row=1, column=1)
        rbRed.grid(row=1, column=2)
        rbYellow.grid(row=1, column=3)

        # add a button, check button, and radio button to frame 2
        frame2 = Frame(window)
        frame2.pack()

        # create a label
        label = Label(frame2, text="Enter your name: ")
        self.name = StringVar()
        entryName = Entry(frame2, textvariable=self.name)

        # create a button
        btGetName = Button(frame2, text="Get Name", command=self.processButton)

        # create a message
        message = Message(frame2, text="It is a widget demo")

        # using the grid manager you can placen the widgets
        label.grid(row=1, column=1)
        entryName.grid(row=1, column=2)
        btGetName.grid(row=1, column=3)
        message.grid(row=1, column=4)

        # add a textbox area
        text = Text(window)
        text.pack()
        text.insert(END, "Tip\n The best way to learn Tkinter is to read")
        text.insert(END, "these carefully designed examples and use them")
        text.insert(END, "to create your applications")

        if __name__ == '__main__':
            window.mainloop()

    def processCheckButton(self):
        print("Check button is " + ("checked " if self.v1.get() == 1 else "unchecked"))

    def processRadioButton(self):
        print(("Red" if self.v2.get == 1 else "Yellow") + " is selected")

    def processButton(self):
        print(f"Your name is {self.name.get()}")


WidgetDemo()
