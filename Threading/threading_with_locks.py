from threading import Thread, Lock
import time

lock = Lock()


def func1():
    print("Thread 1 is waiting for the lock")
    lock.acquire() #if no one has lock, you get lock
    time.sleep(2)
    print("Thread 1 is acqured the lock")
    lock.release()
    print("Thread 1 is released the lock")
    pass

def func2():
    print("Thread 2 is waiting for the lock")
    lock.acquire() #if no one has lock, you get lock
    time.sleep(2)
    print("Thread 2 is acqured the lock")
    lock.release()
    print("Thread 2 is released the lock")
    pass

thread1 = Thread(target=func1)
thread2 = Thread(target=func2)
thread1.start()
thread2.start()



#creates race condition theoritically
# x = 0
# def add_one():
#     global x
#     for i in range(10000000000):
#         x += 1

# def subtract_one():
#     global x
#     for i in range(100000000000):
#         x -= 1

# thread1 = Thread(target=add_one)
# thread2 = Thread(target=subtract_one)

# print(x)


