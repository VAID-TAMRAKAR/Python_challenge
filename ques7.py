numbers=[]

for i in range(5):
    print("Enter a",i+1,"number")
    num=int(input())
    
    numbers.append(num)

print("NUMBER",numbers)

largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num

print("largest number", largest)