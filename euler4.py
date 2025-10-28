import math


def palindromic(product):
    length = len(str(product))
    product = str(product)
    for i in range(math.floor(length/2)):
        if (product[i] != product[length-1-i]):
            return False
    return True

largest=0
for i in range(1, 899):
    for j in range(1, 899):
        product = (1000-i)*(1000-j)
        print(product)
        if product < largest:
            continue
        elif palindromic(product):
            largest=product
print("the largest is: ")
print(largest)
exit()