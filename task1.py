num=int(input("enter a number"))
zeros_container=0
for i in range(1,num+1):
    x=num%i
    # print(f"remainder is {x} for {i}")
    if (x==0):
        zeros_container+=1
# print(zeros_container)
if(zeros_container==2):
    print(f"{num} is a prime number")
else:
    print(f"{num} is not a prime number")