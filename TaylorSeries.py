import numpy as np

iterations = input("Enter your level of Iterations for Taylor series: ")
x = input("Enter your x for ln(1+x): ")
if not iterations.isnumeric() or not x.isnumeric():
    print("please insert number for number of iterations");
else: 
    sum = 0
    x = int(x)
    for i in range(1, int(iterations)+1):
        match i%2:
            case 0:
                sum -= ((x**i)/i)
            case 1:
                sum += ((x**i)/i)
print("the approximation of ln(1+"+str(x)+") given "+str(iterations)+" iterations is: "+str(sum))

