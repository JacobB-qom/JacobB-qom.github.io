# create a file editor to open and save files
from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename

# create the FileEditor class
class FileEditor:
    def __init__(self):
        window = Tk()
        window.title("Text Editor")

        # create a menu bar
        menubar = Menu(window)
        window.config(menu=menubar)  # display the bar

        # create a pulldown menu
        operationMenu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=operationMenu)
        operationMenu.add_command(label="Open", command=self.openFile)
        operationMenu.add_command(label="Save As", command=self.saveFile)
        operationMenu.add_separator()
        operationMenu.add_command(label="Exit", command=window.destroy)

        # create a pulldown menu
        edit = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Edit", menu=edit)
        edit.add_command(label="Edit")

        # add a toolbar frame
        frame0 = Frame(window)
        frame0.grid(row=1, column=1, sticky=W)

        # add images to the frame
        openImage = PhotoImage(file="open.gif")
        saveImage = PhotoImage(file="save.gif")

        # create the folder and the save drive image button
        Button(frame0, image=openImage, command=self.openFile).grid(row=1, column=1, sticky=W)
        Button(frame0, image=saveImage, command=self.saveFile).grid(row=1, column=2,)

        # create a frame
        frame1 = Frame(window)
        frame1.grid(row=2, column=1)

        # add a scroll bar
        scrollbar = Scrollbar(frame1)
        scrollbar.pack(side=RIGHT, fill=Y)

        # adding the textbox
        self.text = Text(frame1, width=40, height=20, wrap=WORD, yscrollcommand=scrollbar.set)
        self.text.pack()
        scrollbar.config(command=self.text.yview)

        # create event listener
        window.mainloop()

    # create the method for opening a file
    def openFile(self):
        file4reading = askopenfilename()
        inFile = open(file4reading, "r")
        self.text.insert(END, inFile.read())
        inFile.close()

    def saveFile(self):
        file4writing = asksaveasfilename()
        outFile = open(file4writing, "w")
        outFile.write(self.text.get(1.0, END))
        outFile.close()

# create file editor gui
FileEditor()
