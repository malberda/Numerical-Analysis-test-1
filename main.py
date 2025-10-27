import numpy as np


#get width/height of matrix
width = input("Enter your width: ");
if not width.isnumeric():
    print("please insert number for matrix width");
else: 
    #intiate arrays
    variableArray = np.zeros([width, width])
    valueArray = np.zeroes([width]);
    #iterate through width by width and get values for gaussian matrix
    for i in range(int(width)):
        for j in range(int(width)):
            variableArray[i][j] = input("enter your value for position "+str(i)+" "+str(j)+": ");
    
    #iterate through width and get values 
    for i in range(int(width)):
        valueArray[i] = input("enter your value for value "+str(i)+": ");

    print(variableArray);
    print(valueArray);