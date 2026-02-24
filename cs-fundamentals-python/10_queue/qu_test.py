from qu import Queue

def main():
    q = Queue()
    print("is q empty: ", q.isEmpty())
    q.enqueue("dog")
    q.enqueue(4)
    print("just entered two values")
    q = Queue()
    print("just createed new q")
    print("Is q empty: ", q.isEmpty())
    q.enqueue("dog")
    q.enqueue(4)
    q.enqueue(True)
    print("size after adding three times: ", q.size())  # FIXED: was `q.size` — missing () printed the method object, not the count
    print("is q empty: ", q.isEmpty())
    q.enqueue(8.4)
    print("removing the first item", q.dequeue())
    print("removing next item", q.dequeue())
    print("size now", q.size())

main()
