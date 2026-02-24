import random
from qu import Queue
class Printer:
    def __init__(self, ppm):
        self.pagerate = ppm
        self.currentTask = None
        self.timeRemaining = 0
    def tick(self):
        if self.currentTask != None:
            self.timeRemaining -= 1
        if self.timeRemaining <= 0:
            self.currentTask = None
    def busy(self):
        if self.currentTask != None:
            return True
        else:
            return False
    def startNext(self, newTask):
        self.currentTask = newTask
        # [FIXED by Claude] Indentation error on line continuation — `60` was not indented
        # properly after the backslash, causing an IndentationError
        self.timeRemaining = newTask.getcust() * \
            60 / self.pagerate
class Task:
    def __init__(self, time):
        self.timestamp = time
        self.pages = random.randrange(1, 41)
    def getStamp(self):
        return self.timestamp
    def getcust(self):
        return self.pages
    def waitTime(self, currenttime):
        return currenttime - self.timestamp
def simulation(numSeconds, pagesPerMinute):
    labprinter = Printer(pagesPerMinute)
    printQueue = Queue()
    waitingTimes = []
    for currentSecond in range(numSeconds):
        if newPrintTask():
            task = Task(currentSecond)
            printQueue.enqueue(task)
            if (not labprinter.busy()) and \
    (not printQueue.isEmpty()):
                nextTask = printQueue.dequeue()
                waitingTimes.append(nextTask.waitTime(currentSecond))
                labprinter.startNext(nextTask)
            labprinter.tick()
            averageWait = sum(waitingTimes) / len(waitingTimes)
    print("Average Wait %6.2f secs %3d tasks remaining." \
        %(averageWait, printQueue.size()))
def newPrintTask():
    num = random.randrange(1, 91)
    if num == 90:
        return True
    else:
        return False
def main():
    for i in range(10):
        simulation(18000, 10)
main()
