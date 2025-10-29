import math

def is_prime(number):
    if number != int(number):
        return False
    if number <= 1:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(number)) + 1, 2):
        if number % i == 0:
            return False
    return True

count = 0
index = 11
primeSquareList = []

while count < 50:
    if is_prime(index):
        primeSquare = index ** 2
        reverse = int(str(primeSquare)[::-1])
        if (reverse != primeSquare and is_prime(math.sqrt(reverse))):
            print(primeSquare)
            count+=1
            primeSquareList.append(primeSquare)
        
    index += 2
print(primeSquareList)
value = 0
for i in range(len(primeSquareList)):
    value +=primeSquareList[i]
print(value)
