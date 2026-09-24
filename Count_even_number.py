N=int(input('Enter a number: '))
count_variable=0
for i in range(1,N+1):
    if i%2==0:
        count_variable=count_variable+1

print(count_variable)
