import threading
import time

sem = threading.Semaphore(2)

def task(name):
    sem.acquire()
    print(f"{name} entered")
    time.sleep(1)
    sem.release()

for i in range(5):
    threading.Thread(target=task, args=(f"Task {i}",)).start()
