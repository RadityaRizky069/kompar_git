import time

data = 5

def kuadrat(x):
    time.sleep(2)
    return x * x

def pangkat_tiga(x):
    time.sleep(2)
    return x * x * x

def kali_dua(x):
    time.sleep(2)
    return x * 2

start_time = time.time()

h1 = kuadrat(data)
h2 = pangkat_tiga(data)
h3 = kali_dua(data)

end_time = time.time()

print("Hasil MISD:", h1, h2, h3)
print("Waktu Eksekusi MISD:", round(end_time - start_time, 2), "detik")