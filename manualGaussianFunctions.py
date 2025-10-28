def swapRows(r1, r2, variableArray, valueArray):
    tempRow = variableArray[r1]
    variableArray[r1] = variableArray[r2]
    variableArray[r2] = tempRow
    
    tempRow = valueArray[r1]
    valueArray[r1] = valueArray[r2]
    valueArray[r2] = tempRow
    
def scaleRow(r1, scale, variableArray, valueArray):
    for i in range(len(valueArray)):
        print(i)
        variableArray[r1][i] *= scale
    valueArray[r1] *= scale