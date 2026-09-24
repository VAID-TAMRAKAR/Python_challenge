numbers=[]

for i in range(5):
    print("Enter a",i+1,"number")
    num=int(input())
    
    numbers.append(num)

print("NUMBER",numbers)

count_var=0
for i in numbers:
    if i%2==0:
        print("This is a even number: ",i)
        count_var=count_var+1
        
print("Total even number",count_var)