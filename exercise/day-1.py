fruits = ["Jeruk", "Mangga", "Pisang"]
print(fruits[0], fruits[2])

nums = [1, 2, 3]
for num in nums:
    fruits.append(num)

fruits[1] = 'Apel'

nums2 = []
i = 1

while i <= 6:
    if i % 2 == 0:
        nums2.append(i)
    i += 1

list1 = [1,2,3]
list2 = [4,5,6]
list1.extend(list2)

print(nums2)
print(fruits)
print(list1)

list3 = [5,2,9,1,7]
list3.sort(reverse=True)

print(list3)
alphabets = ['a', 'b', 'c', 'd']
print(f"Jumlah Alphabet: {len(alphabets)}")

nums3 = [10, 20, 30, 40, 50]

for num in nums3:
    print(num)

squares = [i**2 for i in range(1, 6)]
print(squares)