# Circular Queue ->
# Solves the problem of memory re-allocation in linear array queues
# Implementation + all operations performed on a Circular Queue


class Queue:
    def __init__(self, maxSize):
        self.items = maxSize * [None]
        self.maxSize = maxSize
        self.start = -1
        self.top = -1
        # Time complexity => O(1)
        # Space complexity => O(n)

    def __str__(self):
        values = [str(x) for x in self.items]
        return ' '.join(values)

    # isFull() -> Checks if the circular queue has reached capacity
    def isFull(self):
        if self.top + 1 == self.start:
            return True
        elif self.start == 0 and self.top + 1 == self.maxSize:
            return True
        else:
            return False
        # Time complexity => O(1)
        # Space complexity => O(1)

    # isEmpty() -> Checks if the circular queue has no elements
    def isEmpty(self):
        if self.top == -1:
            return True
        else:
            return False
        # Time complexity => O(1)
        # Space complexity => O(1)

    # enqueue() -> Inserts an element at the rear (top) of the queue
    def enqueue(self, value):
        if self.isFull():
            return "The queue is full"
        else:
            if self.top + 1 == self.maxSize:
                self.top = 0
            else:
                self.top += 1
                if self.start == -1:
                    self.start = 0
            self.items[self.top] = value
            return "The element is inserted at the end of the Queue"
        # Time complexity => O(1)
        # Space complexity => O(1)

    # dequeue() -> Removes and returns the element at the front (start) of the queue
    def dequeue(self):
        if self.isEmpty():
            return "The queue is empty"
        else:
            first_element = self.items[self.start]
            old_start = self.start

            # If only one element was in the queue, reset pointers
            if self.start == self.top:
                self.start = -1
                self.top = -1
            # Wrap around to index 0 if start reaches the end of the list
            elif self.start + 1 == self.maxSize:
                self.start = 0
            else:
                self.start += 1

            self.items[old_start] = None
            return first_element
        # Time complexity => O(1)
        # Space complexity => O(1)

    # peek() -> Returns the front element without removing it
    def peek(self):
        if self.isEmpty():
            return "The queue is empty"
        else:
            return self.items[self.start]
        # Time complexity => O(1)
        # Space complexity => O(1)

    # delete() -> Resets and clears the entire queue
    def delete(self):
        self.items = self.maxSize * [None]
        self.top = -1
        self.start = -1
        # Time complexity => O(1)
        # Space complexity => O(1)


# --- PyCharm Test Block ---
if __name__ == "__main__":
    cq = Queue(3)
    print("Is Empty:", cq.isEmpty())       # True

    cq.enqueue(10)
    cq.enqueue(20)
    cq.enqueue(30)
    print("Queue after 3 enqueues:", cq)   # 10 20 30
    print("Is Full:", cq.isFull())         # True
    print("Overflow check:", cq.enqueue(40))  # The queue is full

    print("Dequeued:", cq.dequeue())       # 10
    print("Peek front:", cq.peek())        # 20

    # Wrap-around insertion at index 0
    cq.enqueue(40)
    print("Queue after wrap-around:", cq)  # 40 20 30

    cq.delete()
    print("Queue after delete:", cq)       # None None None
