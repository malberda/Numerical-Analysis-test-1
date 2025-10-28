def swapRows(r1, r2, variableArray, valueArray):
    tempRow = variableArray[r1]
    variableArray[r1] = variableArray[r2]
    variableArray[r2] = tempRow
    
    tempRow = valueArray[r1]
    valueArray[r1] = valueArray[r2]
    valueArray[r2] = tempRow
    
def scaleRow(r1, scale, variableArray, valueArray):
    for i in range(len(valueArray)):
        variableArray[r1][i] *= scale
    valueArray[r1] *= scale
    
def addRows(r1, r2, variableArray, valueArray):
    for i in range(len(valueArray)):
        variableArray[r1][i] += variableArray[r2][i]
    valueArray[r1] += valueArray[r2]
    
def subtractRows(r1, r2, variableArray, valueArray):
    for i in range(len(valueArray)):
        variableArray[r1][i] -= variableArray[r2][i]
    valueArray[r1] -= valueArray[r2]