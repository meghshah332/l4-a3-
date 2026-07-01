print("enter the marks obtained in 4 subjects:")

a=int(input("enter marks for math out of 80: "))
b=int(input("enter marks for science out of 80: "))
c=int(input("enter marks for english out of 80: "))
d=int(input("enter marks for computer out of 80: "))

sum=a+b+c+d

percentage=(sum/320)*100


print("the total marks obtained is:", sum)
print("the percentage of marks obtained is:", percentage)