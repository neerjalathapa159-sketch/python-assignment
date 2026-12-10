num = int(input("enter a number:"))

if num>0 :
    print("positive")
elif num<0:
    print("negative")


if num>=1 and num<=10:
    print(f"{num} is small number")

elif num>100:
    print("big number")

else:
    print("ivalid number")

if num%2 ==0:
    print(f"{num} is even")   

else:
    print(f"{num}is odd")