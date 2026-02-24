# Change this code to fit the needs of the asignment
import random
from qu import Queue
class Checker:
    def __init__(self, customer):
        self.itemrate = customer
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
    def startNext(self, newCustomer):
        self.currentTask = newCustomer
        self.timeRemaining = newCustomer.getItems() * 60 / self.itemrate     

class Task:
    def __init__(self, time):
        self.timestamp = time
        self.items = random.randrange(1, 21)
    def getStamp(self):
        return self.timestamp
    def getItems(self):
        return self.items
    def waitTime(self, currenttime):
        return currenttime - self.timestamp
def simulation(numMinutes, itemsPerMinute):
    selfCheckout = Checker(itemsPerMinute)
    waitQueue = Queue()
    waitingTimes = []
    for currentSecond in range(numMinutes):
        if newTask():
            task = Task(currentSecond)
            waitQueue.enqueue(task)
        if (not selfCheckout.busy()) and (not waitQueue.isEmpty()):
            nextTask = waitQueue.dequeue()
            waitingTimes.append(nextTask.waitTime(currentSecond))
            selfCheckout.startNext(nextTask)
        selfCheckout.tick()
    averageWait = sum(waitingTimes) / len(waitingTimes)
    # [FIXED by Claude] String format operator `%` was on a new line without proper
    # continuation — Python saw it as a separate expression. Combined onto one line.
    print("Average Wait %6.2f secs %3d customers remaining." % (averageWait, waitQueue.size()))
    
def newTask():
    num = random.randrange(1, 181)
    if num == 180:
        return True
    else:
        return False
    
def main():
    for i in range(20):
        simulation(36000, 10)
main()