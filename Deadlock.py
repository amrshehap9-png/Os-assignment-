import threading
import time

lock1 = threading.Lock()
lock2 = threading.Lock()

def task1():
    lock1.acquire()
    time.sleep(1)
    lock2.acquire()

def task2():
    lock2.acquire()
    time.sleep(1)
    lock1.acquire()

t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)

t1.start()
t2.start()
