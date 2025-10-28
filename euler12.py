import math

def getDivisorCount(value):
    count = 0
    for i in range(1, int(math.sqrt(value))+1):
        if value%i == 0:
            count += 1
            if i*i != value:
                count +=1
    return count
            
triangleNumber = 0
index = 1
divisorCount = 0
while divisorCount <= 500:
    triangleNumber += index
    index += 1
    divisorCount = getDivisorCount(triangleNumber)
    print(str(triangleNumber)+": "+str(divisorCount))
print(divisorCount)
    