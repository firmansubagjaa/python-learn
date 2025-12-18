# Level 1 - Pemanansan (basic list)
print("Level 1 - Pemanasan (basic list)")
print("====Showing numbers in list====")
nums = [3, 7, 1 , 9, 4]
for num in nums:
    print(num)

print("\n====Add 'Mangga' in fruits====")
fruits = ["apel", "pisang", "jeruk"]
print(f"Sebelum ditambahkan: {fruits}")
fruits.append('Mangga')
print(f"Sesudah ditambahkan: {fruits}")

print("\n==== Change number 30 to 35 in angka list. ====")
angka = [10, 20, 30, 40]
print("Sebelum diubah:", angka)
angka[2] = 35
print("Sesudah diubah: ", angka)

print("\n====================================")
print("Level 2 = Menengah (Loop + List)")
print("==== Mencetak nilai di dalam list ====")
nilai = [80, 75, 90, 60, 85]
for num in nilai:
    print(num)

print("\n ==== Mencari nilai genap ====")
angka = [1, 2, 3, 4, 5, 6, 7, 8]
print("List data: ", angka)
for num in angka:
    if num % 2 == 0:
        print(num)

print("\n==== Capitalize ====")
nama = ["andi", "budi", "citra"]
print("Before: ", nama)
list = []
for name in nama:
    list.append(name.capitalize())
print("After: ", list)

print("\n====================================")
print("Level 3 - Ngasah Otak")
print("==== Mencari nilai terbesar dan terkecil ====")
data = [5, 2, 9, 1, 7]
max = 0
min = 0

for num in data:
    if max >= num & min <= max:
        max = num
    if min >= num & max <= min:
        min = num

print(f"Nilai terbesar: {max}\nNilai terkecil: {min}")

print("\n==== Validasi angka genap ====")
angka1 = [2, 4, 6, 8]
isEven = True
for num in angka1:
    if num % 2 != 0:
        isEven = False
        print("Tidak semua genap.")
        break

if isEven == True:
    print("Semua genap")

print("\n====================================")
print("Challenge Mini")
print("==== Dikuadratkan ====")
angka2 = [1, 2, 3, 4, 5]
result = []
for num in angka2:
    result.append(num**2)
print(result)