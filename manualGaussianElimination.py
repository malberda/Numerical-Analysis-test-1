import numpy as np
from manualGaussianFunctions import *

#get width/height of matrix
width = '3'; #test value
# width = input("Enter your width: ")
if not width.isnumeric():
    print("please insert number for matrix width")
else: 
    width = int(width)
    #intiate arrays
    variableArray = np.zeros([width, width])
    valueArray = np.zeros([width])
    #iterate through width by width and get values for gaussian matrix
    variableArray = [[3,2,1],[4,3,2],[5,4,3]]#test values
    # for i in range(width):
    #     for j in range(width):
    #         variableArray[i][j] = input("enter your value for position "+str(i)+" "+str(j)+": ")
    
    #iterate through width and get values 
    valueArray = [10,12,14]; #test valuesle
    # for i in range(width):
    #     valueArray[i] = input("enter your value for value "+str(i)+": ")


    #begin manual gaussian elimination
    finished = False
    while not finished:
        print(variableArray)
        print(valueArray)
        print("Please select from the following list:\n swap Rx Ry; \n scale Rx y value to be scaled;\n add Rx Ry adds row x to row y;\n subtract Rx Ry subtracts row x from row y;\n finish;\n")
        userInput = input("What would you like to do? ")
        userInput = userInput.split()
        if len(userInput) == 3:
            match userInput[0]:
                case "swap":
                    swapRows(int(userInput[1]), int(userInput[2]), variableArray, valueArray)
                case "scale":
                    scaleRow(int(userInput[1]), float(userInput[2]), variableArray, valueArray)
                case "add":
                    addRows(int(userInput[1]), int(userInput[2]), variableArray, valueArray)
                case "subtract":
                    subtractRows(int(userInput[1]), int(userInput[2]), variableArray, valueArray)
                case _:
                    finished = True
        else:
            finished = True
        print("\n\n")

    print(variableArray)
    print(valueArray)
    
    
    