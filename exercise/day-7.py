print("\n========= DSA Versi Santai =========")
print("Bagian 1 |")
print("====================================")

#1. Hitung TOTAL semua angka
data = [3, 7, 3, 2, 7, 9, 3]

total = 0
for num in data:
    total += num

print(f"Total: {total}")

#2. Cari angka TERBESAR
max_val = data[0]
for num in data:
    if max_val < num:
        max_val = num
print(f"Terbesar: {max_val}")

# 3. Hitung berapa kali angka 3 muncul
count_of_three = 0
for num in data:
    if num == 3:
        count_of_three += 1
print(f"Jumlah angka 3: {count_of_three}")

# 4. Cek apakah ada angka 5
isTrue = False
for num in data:
    if num == 5:
        isTrue = True
        break
print(f"Apaka ada angka 5? {isTrue}")

# 5 Hitung jumlah angka GENAP
count_of_genap = 0
for num in data:
    if num % 2 == 0:
        count_of_genap += 1
print(f"Jumlah angka genap: {count_of_genap}")
print("====================================")

print("Bagian 2 |")
print("====================================")
#1. Pisahkan angka ganjil & genap
data2 = [4, 7, 2, 9, 10, 3]
genap = []
ganjil = []

for num in data2:
    if num % 2 == 0:
        genap += [num]
    if num % 2 != 0:
        ganjil += [num]
print(f"Genap: {genap}")
print(f"Ganjil: {ganjil}")

#2. Hitung jumlah angka > rata-rata
data3 = [60, 70, 80, 90, 100]
total = 0
length_of_data3 = 0
for num in data3:
    total += num
    length_of_data3 += 1
avg = total / length_of_data3
print(f"Rata-rata: {avg}")
count_greather_than_avg = 0
for num in data3:
    if num > avg:
        count_greather_than_avg += 1
print(f"Jumlah angka > rata-rata: {count_greather_than_avg}")
    
#3. Cari nilai TERENDAH ke-2
data4 = [5, 2, 8, 1, 3]

min1 = data4[0]
min2 = float('inf')

for num in data4:
    if num < min1:
        min2 = min1
        min1 = num
    elif num < min2 and num != min1:
        min2 = num