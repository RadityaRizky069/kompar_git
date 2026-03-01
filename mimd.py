# MIMD
from multiprocessing import Process
import time
import os

def kuadrat(data):
    print(f"Proses {os.getpid()} - Kuadrat: {data * data}")
    time.sleep(2)

def pangkat_tiga(data):
    print(f"Proses {os.getpid()} - Pangkat Tiga: {data * data * data}")
    time.sleep(2)

if __name__ == "__main__":
    start_time = time.time()

    p1 = Process(target=kuadrat, args=(4,))
    p2 = Process(target=pangkat_tiga, args=(3,))

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    end_time = time.time()

    print("Waktu Eksekusi MIMD:", round(end_time - start_time, 2), "detik")