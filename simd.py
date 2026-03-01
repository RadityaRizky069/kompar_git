import numpy as np
import time

data = np.array([1, 2, 3, 4])

start_time = time.time()

time.sleep(2)  
hasil = data * data

end_time = time.time()

print("Hasil SIMD:", hasil)
print("Waktu Eksekusi SIMD:", round(end_time - start_time, 2), "detik")