print("\n==== Level 1 - Kenalan & Bedanya ====")
print("1. List vs Tuple")
data_list = [10, 20, 30]
data_tuple = (10, 20, 30)

print(data_list[2])
print(data_tuple[2])
data_list += [40]
data_tuple += (40,)
print(data_list)
print(data_tuple)

"""
Output:
[10, 20, 30, 40]
(10, 20, 30, 40)
"""

print("\n2. Ubah data")
nums1 = (70, 80, 90)
print(f"Sebelum diubah: {nums1}")
list = []

for num in nums1:
    list += [num]

print(f"Sesudah diubah: {list}")

print("\n3. Loop Tuple")
animals = ("kucing", "anjing", "kelinci")
count = 0
for animal in animals:
    count += 1

print("Jumlah elemen di dalam tuple: ", count)

print("\n Filter data")
nums2 = [1,2,3,4,5,6,7,8,9,10]
tupleData = ()
for num in nums2:
    if num % 2 != 0:
        tupleData += (num,)

print("Setelah di filter only angka ganjil: ", tupleData)

print("\n==== Level 3 - Ngasah Logika ====")
print("tuple di Dalam List")
students = [
    ("Andi", 80),
    ("Budi", 90),
    ("Citra", 75)
]
total = 0

for student in students:
    total += student[1]
    if student[1] > 80:
        print(student)

total /= 3
print("Rata-rata nilai: ", total)

"""
Output:
tuple di Dalam List
('Budi', 90)
Rata-rata nilai:  81.66666666666667
"""

print("\n6. Unpacking Tuple")
koordinat = (4, 7)
x, y = koordinat

print(f"X = {x} dan Y = {y}")

print("\n==== Challenge ====")
print("7. Immutability Test")
data = (1,2,3)
print(data)
# data[1] = 5 #TypeError: 'tuple' object does not support item assignment

print("\n==== Bonus ====")
print("8. List of Tuples -> Sorting")
products = [
    ("Laptop", 15000000),
    ("Mouse", 150000),
    ("Keyboard", 350000)
]

for i in range(len(products)):
    for j in range(i + 1, len(products)):
        if products[i][1] > products[j][1]:
            products[i], products[j] = products[j], products[i]

print(products)