# x = 6
# print(type(x))  # Output: <class 'int'>
# print(id(x))
# x = 6.0
# print(type(x))  # Output: <class 'float'>
# print(id(x))
# x = 1+2j
# print(type(x))  # Output: <class 'complex'>
# print(id(x))

# print("\n")

# '''
# String:
# - Karakter yang berurutan.
# '''
# s = "Hello, World!"
# print(type(s))  # Output: <class 'str'>


# # Multi-line string
# msg = """
# Hallo!
# Selamat datang di dunia Python.
# Semoga harimu menyenangkan!
# """
# print(msg)

# # Indexing string
# x = "Firman"
# print(x[3:])
# # In there, we can't change a substring because it's immutable.

# # Menampilkan teks/string berdasarkan input dari penggunan dengan berbagai cara.
# # 1. Formatted String

# name = "Firman Subagja"
# print(f"Hello, nama saya {name}")

# # 2. %-Formatting
# Name = "Firman Ganteng"
# print("Nama saya %s" % (Name))

# """
# List [...] => jenis kumpulan data terurut (ordered sequence)
# dan salah satu tipe data yang sering digunakan pada
# Python.
# - Muttable -> nilai di dalam list bisa berubah
# - Konsep indexing -> pengambilan data dalam Python berdasarkan indeks
# - Konsep slicing -> pengambilan data berdasarkan indeks dari rentang tertentu.
# sequence[start:stop:step]
#    - start -> indeks pertama yang diambil
#    - stop -> indeks terakhir yang diambil
#    - step -> jumlah elemen yang ingin dilewati diantara elemen slice
#              Secara default niali step = 1
# """

# listVal = [1, 2, 3, 'firman']
# print(listVal)
# print(type(listVal))
# print(id(listVal))

# listVal[1] = "Subagja"
# print(listVal)
# print(type(listVal))
# print(id(listVal))

# # Pengambilan data berdasarkan index
# print("\n\n=== INDEXING ====")
# print(listVal[1]) # "Subagja"
# print(listVal[0]) # 1
# print(listVal[-1]) # 'firman' -> mengambil nilai dari index terakhir
# print(listVal[-2]) # 3

# # slicing
# print("\n\n=== SLICING ====")
# x = ["laptop", "monitor", "mouse", "mousepad", "keyboard", "webcam", "microphone"]

# print(x)
# print(x[0:5:2])
# print(x[1:]) # -> slicing setelah index ke-0
# print(x[:3]) # -> slicing sebelum index ke-3

# print("==== Tuple ====")
# print("Level 1 - dasar tupe")
# print("1. Mencetak nilai di dalam Tuple.")
# nums1 = (10, 20, 30, 40)
# for num in nums1:
#     print(num)
# print(f"Elemen pertama: {nums1[0]}")
# print(f"Elemen terakhir: {nums1[len(nums1) - 1]}")

# print("\n2. Cek error pada tuple")
# buah = ("apel", "pisang", "jeruk")
# print(buah)
# # buah[1] = "mangga"
# # print(TypeError)
# # Errornya karena tuple tidak support untuk mengubah nilai dan bersifat immutable

# data = (5,)
# print(type(data))
# # karena tuple ini tipe data yang bersifat immutable?

# print("\n=================")
# print("Level 2 - Tuple + Loop + Operasi Dasar")
# print("4. Menghitung total nilai di dalam tuple")
# nums2 = (80, 75, 90, 60, 85)
# total = 0
# for num in nums2:
#     total += num
# print("Total nilai: ", total)

# print("\n5. Menentukan angka ganjil")
# nums3 = (1, 2, 3, 4, 5, 6, 7, 8)
# numsOfOdd = ()
# for num in nums3:
#     if num % 2 != 0:
#         numsOfOdd += (num,)
# print(numsOfOdd)

# print("\n6. Capitalize")
# names = ("andi", "budi", "citra")
# result = ()
# for name in names:
#     capital = name.capitalize()
#     result += (capital, )
# print(result)

# print("\n======================")
# print("Level 3 - Tuple Lebih Realistis")
# print("7. Tuple unpacking")
# mhs = ("Firman", 21, "Computer Science")
# name, age, major = mhs
# print(f"Nama: {name}\nUmur: {age}\nJurusan: {major}")

# point = (3,7)
# x, y = point
# distance = (x**2 + y**2)
# print(distance)

# print("\n===============================")
# print("Challenge Mini (Tuple + Logic)")
# print("Min and Max")

# nums4 = (70, 85, 90, 60, 75)
# min = nums4[0]
# max = nums4[len(nums4) - 1]
# for num in nums4:
#     if min >= num:
#         min = num
#     if max <= num:
#         max = num
# print("Nilai tertinggi: ", max)
# print("Nilai terendah: ", min)

# print("\n10. Filter nilai")
# students = (("andi", 80), ("budi", 90), ("citra", 85))

# for student in students:
#     if student[1] >= 85:
#         print(student)

# """
# 1. Kapan sebaiknya kita pakai tuple dibanding list?
# Jawab: 
# - Pada saat nilainya hanya Read-only sehingga data tidak dapat dirubah
# - Menghindari timpa data
# 2. Apa keuntungan tuple dibanding list?
# - Bersifat Read Only
# """

# print("\n==== Set =====")
# """
# Method:
# UNION -> Mengabungkan elemen unik dari dua set
# INTERSECTION -> Elemen yang sama di kedua set
# DIFFERENCE -> Elemen A yang TIDAK ada di B
# SYMMETRIC_DIFFERENCE -> Elemen yang TIDAK sama.
# """
# A = {1, 2, 3, 4}
# B = {3, 4, 5, 6}
# UNION = A.union(B)
# INTERSECTION = A.intersection(B)
# DIFFERENCE = A.difference(B)
# SYMMETRIC_DIFFERENCE = A.symmetric_difference(B)
# print("Default:", A, B)
# print(f"UNION: {UNION}")
# print(f"INTERSECTION: {INTERSECTION}")
# print(f"DIFFERENCE (SELISIH): {DIFFERENCE}")
# print(f"symmetric_difference: {SYMMETRIC_DIFFERENCE}")

# print("\nContoh:")
# today = {"andi", "budi", "citra"}
# yesterday = {"budi", "dodi"}

# # User yang aktif dua hari berturut-turut
# print(today & yesterday)

# # User baru hari ini
# print(today - yesterday)

print("========= Dictionary =========")
print("= Level 1 - Dasar Dictionary =")
print("==============================")
print("1. Membuat & Mengakses Dictionary")
mahasiswa = {
    "nama": "Andi",
    "umur": 20,
    "jurusan": "Informatika"
}
print("Nama     : ", mahasiswa["nama"])
print("Jurusan  : ", mahasiswa["jurusan"])

print("\n2. Menambah & Mengubah Data")
data = {
    "apel": 5000,
    "pisang": 3000
}
print(data)
data["jeruk"] = 400
print(data)
data["apel"] = 6000
print(data)

print("\n3. Menghapus Data")
stok = {
    "buku": 10,
    "pulpen": 20,
    "penghapus": 5
}
print(stok)
stok.pop("penghapus")
print(stok)
print("==============================")
print("==============================")
print("= Level 2 - Loop Dictionary ==")
print("==============================")
print("4. Loop Key & Value")
values = {
    "Andi": 80,
    "Budi": 90,
    "Citra": 75
}

for x in values:
    print(f"Siswa: {x}")
    print(f"Nilai: {values[x]}\n")

print("\n5. Filter data")

for x in values:
    if values[x] >= 80:
         print(f"Siswa: {x}")
         print(f"Nilai: {values[x]}\n")

print("==============================")
print("Level 3 - Logika & Kasus Nyata")
print("==============================")

data_nilai_1 = {
    "Andi": 80,
    "Budi": 90,
    "Citra": 75,
    "Dodi": 85
}

avg = 0
for value in data_nilai_1:
    avg += data_nilai_1[value]
print(f"Rata-rata data_nilai_1: {avg/len(data_nilai_1)}")

print("7. Cari Nilai Tertinggi")
nilai_maks = data_nilai_1["Andi"]
for value in data_nilai_1:
    if nilai_maks <= data_nilai_1[value]:
        nilai_maks = data_nilai_1[value]
print(nilai_maks)
    
print("==============================")
print("========== Challege ==========")
print("==============================")
print("8. Sistem Penilaian")
data_nilai_2 = {
    "Andi": 85,
    "Budi": 70,
    "Citra": 90,
    "Dodi": 60
}

# print(data_nilai_2.get("Andi"))

# for value in data_nilai_2:
#     if data_nilai_2[value] >= 75:
        

# print(data_nilai_2)



