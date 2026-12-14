#Queue is data structure that store items in a FIFO (First-in/First-out) manner.
#* A new addition to the queue happens end of the queue
#FIFO method
from os.path import curdir


#Creation of queue without capacity
class Queue:
    def __init__(self):
        self.items = []

    #__str__method to print the queue
    def __str__(self):
        values = [str(x) for x in self.items]
        return ''.join(values)

    #Is_empty-> Checks whether the queue is empty or not
    def isEmpty(self):
        if self.items == []:
            return True
        else:
            return False
        #Time complexity -> o(1)
        #Space complexity -> o(1)

    #enqueue method-> Adding the elements at the last of the queue
    def enqueue(self, value):
        self.items.append(value)
        #Time complexity -> o(1)
        #Space complexity -> o(1)

    #Dequeue method -> Removes and returns the oldest element waiting at the front of the queue
    def dequeue(self):
        if self.isEmpty():
            return "There is no element in the queue"
        else:
            return self.items.pop(0)
    #Time complexity -> o(n)-> Elements shifting
    #Space complexity -> o(1)

    #Peek() method-> Returns the first element from the queue
    def peek(self):
        if self.isEmpty():
            return "There is no element in the queue"
        else:
            return self.items[0]
    #Time complexity -> o(1)
    #Space complexity -> o(1)

    #Delete_method-> Delete all the elements from the queue
    def delete(self):
        self.items = None
    #Time complexity -> o(1)
    #Space complexity -> o(1)

customQueue = Queue()
print(customQueue.isEmpty())
customQueue.enqueue(1)
customQueue.enqueue(2)
customQueue.enqueue(3)
print(customQueue)
customQueue.dequeue()
print(customQueue)
customQueue.peek()
customQueue.delete()
print(customQueue)













