# randomly show 4 cards
from tkinter import *
import random

class DeckOfCardsGUI:
    def __init__(self):
        # create window
        window = Tk()
        window.title("Pick Four Cards Randomly")

        # store images for cards
        self.imageList = []

        # append the image to the imagelist
        for i in range(1, 55):
            self.imageList.append(PhotoImage(file="card/" + str(i) + ".gif"))

        # create a frame to hold the labels
        frame = Frame(window)
        frame.pack()

        # a list of four labels
        self.labelList = []
        for i in range(4):
            self.labelList.append(Label(frame, image=self.imageList[i]))
            self.labelList[i].pack(side=LEFT)

        Button(window, text="Shuffle", command=self.shuffle).pack()

        window.mainloop()

    def shuffle(self):
        random.shuffle(self.imageList)
        for i in range(4):
            self.labelList[i]["image"] = self.imageList[i]

            
# create gui
DeckOfCardsGUI()


