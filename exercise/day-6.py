# print("\n========= DSA 1 | Array/List =========")
# data = [75,90,60,85,95,70]
# max_val = data[0]
# min_val = data[0]
# total = 0
# greater_than_eighty = 0
# isTrue = False
# for value in data:
#     if max_val <= value:
#         max_val = value;
#     if min_val >= value:
#         min_val = value
    
#     total += value

#     if value >= 80:
#         greater_than_eighty += 1
    
#     if value == 100:
#         isTrue = True


# print(f"1. Nilai terbesar: {max_val}")
# print(f"2. Nilai terkecil: {min_val}")
# print(f"3. Total nilai: {total}")
# print(f"4. Rata-rata nilai: {total / len(data)}")
# print(f"5. Jumlah nilai >= 80: {greater_than_eighty}")
# print(f"6. Apakah ada nilai 100? {isTrue}")
# print("======================================")

print("\n========= DSA 1 | Dictionary =========")
data = [80, 90, 80, 75, 90, 80, 70]

freq = {}
for value in data:
    if value in freq:
        freq[value] += 1
    else:
        freq[value] = 1
print(freq)
