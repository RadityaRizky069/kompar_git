import time

data = [1, 2, 3, 4]

start_time = time.time()

hasil = []
for x in data:
    time.sleep(2)  
    hasil.append(x * x)

end_time = time.time()

print("Hasil SISD:", hasil)
print("Waktu Eksekusi SISD:", round(end_time - start_time, 2), "detik")