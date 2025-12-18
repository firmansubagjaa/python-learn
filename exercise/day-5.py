print("\n=================================")
print("LATIHAN KONVERSI TIPE DATA PYTHON")
print("=================================")
print("\nSoal 1 - Konversi Numerik Dasar (Mudah)")
a = "15"
b = "27"
total = int(a) + int(b)
print(f"Output:\nTotal = {total}")
print(type(total))
print("=================================")
print("\nSoal 2 -Gabungan String & Bilangan (Sedang)")
name = "Udin"
age = 17
print(f"{name} is {str(age)} years old.")
print("=================================")

print("\nSoal 3 - Float & Integer (Sedang)")
x = 8
y = 0.5
result = float(x) + y
print(f"Output:\n{result}\n{type(result)}")
print("=================================")

print("\nSoal 4 - Konversi List ke Set ke List (Menengah)")
data = ["apel", "apel", "pisang", "jeruk", "pisang"]
remove_duplicate = set(data)
to_list_again = list(remove_duplicate)
print(to_list_again)

print("=================================")
print("\n Soal 5 - String ke List of int (Menengah)")
raw = "10,20,30,40,50"
numbers = []
for x in raw.split(","):
    numbers.append(int(x))
print(numbers)
print(len(numbers))

print("=================================")
print("\nSoal 6. Dictionary Values jadi List (Menengah)")
nilai = {"A": "90", "B": "75", "C": "85"}

scores = list()
avg = 0
for x in nilai:
    to_int = int(nilai[x])
    scores.append(to_int)
    avg += to_int
print(scores)
print(avg/len(scores))

# print("=================================")
# print("Soal 7 - Input Konversi (Menantang)")
# berat = int(input("Masukkan berat (kg): "))
# tinggi = int(input("Masukkan tinggi (cm): "))

# bmi = berat / ((tinggi/100)**2)
# print(bmi)

print("=================================")
print("\nSoal 8 - Implicit Conversion")
angka1 = 10
angka2 = 2.7
result = angka1 + angka2
print(result)
print(type(result))