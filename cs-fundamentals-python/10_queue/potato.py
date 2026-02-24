from qu import Queue
import random

def hotPotato(nameList):
    simQueue = Queue()
    for name in nameList:
        simQueue.enqueue(name)
    while simQueue.size() > 1:
        num = random.randint(1, 10)
        for i in range(num):
            simQueue.enqueue(simQueue.dequeue())
        simQueue.dequeue()
    return simQueue.dequeue()

def main():
    names = ["Bill", "Mary", "Sally", "John", "Martha", "Larry"]
    print(hotPotato(names))

main()
