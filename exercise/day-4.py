print("\n==============================")
print("==== Level 1 - Dasar set =====")
print("==============================")
print("1. Membuat Set & Unik")
data = [1,2,2,3,4,4,5]
dataSet = set()
for num in data:
    dataSet.add(num)
print(dataSet)
# Kenapa nilainya berkurang? karena pada set ini jika ada nilai duplikat, maka secara otomatis nilai tersebut akan dihapus.

print("\n2. Membership Test")
nums = {10, 20, 30, 40}
print(False if 20 not in nums else True) 
print(False if 50 not in nums else True) 

print("\n==============================")
print("= Level 2 - Operasi Himpunan =")
print("==============================")

print("3. Operasi Himpunan")
A = {1,2,3}
B = {3,4,5}
print(f"Sebelum digabung (union): {A} dan {B}")
print(f"Sesudah digabungkan: {A.union(B)}")

print("\n4. Intersection")
python_students = {"andi", "budi", "citra"}
java_students = {"budi", "dodi"}
print(f"Siswa yang belajar Python: {python_students}")
print(f"Siswa yang belajar Java: {java_students}")
print("Siswa yang belajar Python dan Java: ",python_students.intersection(java_students))

print("\n5. Difference")
all_user = {"andi", "budi", "citra", "dodi"}
inactive_users = {"citra", "dodi"}
print("Semua user: ", all_user)
print("User yang tidak aktif: ", inactive_users)
print("User yang aktif: ", all_user.difference(inactive_users))

print("\n==============================")
print("=== Level 3 - Logic & Loop ===")
print("==============================")
print("6. Filter dengan Set")
values = [70,80,80,90,100,70]
filterSet = set()
for value in values:
    if value > 80:
        filterSet.add(value)
print(f"Nilai >= 80: {filterSet}")

print("\n7. Hitung Irisan Manual")
A = {10, 20, 30}
B = {20, 30, 40}
newSet = set()
for value in A:
    newSet.add(value)
for value in B:
    newSet.add(value)
print(f"Hasil irisan dari A dan B: {newSet}")
print("\n==============================")
print("========= Challenge ==========")
print("==============================")
print("8. Case Dunia Nyata")
login_today = {"andi", "budi", "citra", "eka"}
login_yesterday = {"budi", "dodi", "eka"}
print(f"User baru login hari ini: {login_today}")
print(f"User tidak login dua hari berturut-turut: {login_yesterday}")
print(f"User yang tidak login hari ini tapi login kemarin: {login_today.difference(login_yesterday)}")

print("\n9. Set Comprehension")
data = [1, 2, 3, 4, 5, 6]
even_set = set()
for value in data:
    if value % 2 == 0:
        even_set.add(value**2)
print("Angka genap: ", even_set)