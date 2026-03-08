num=int(input("Enter number: "))
val=[1000,900,500,400,100,90,50,40,10,9,5,4,1]
sym=["M","CM","D","CD","C","XC","L","XL","X","IX","V","IV","I"]
roman=""
for i in range(len(val)): roman+=sym[i]*(num//val[i]); num%=val[i]
print("Roman:",roman)