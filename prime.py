n = int(input("Enter a number :"))

for number in range(2,n):
    if(n%number) == 0:
        print("number is not prime")
        break
else:
    print("Number is prime")
