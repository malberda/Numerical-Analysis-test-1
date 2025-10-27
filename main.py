import numpy as np


#get width/height of matrix
# width = '3'; #test value
width = input("Enter your width: ");
if not width.isnumeric():
    print("please insert number for matrix width");
else: 
    width = int(width);
    #intiate arrays
    variableArray = np.zeros([width, width])
    valueArray = np.zeros([width]);
    #iterate through width by width and get values for gaussian matrix
    # variableArray = [[3,2,1],[4,3,2],[5,4,3]]#test values
    for i in range(width):
        for j in range(width):
            variableArray[i][j] = input("enter your value for position "+str(i)+" "+str(j)+": ");
    
    #iterate through width and get values 
    # valueArray = [10,12,14]; #test valuesle
    for i in range(width):
        valueArray[i] = input("enter your value for value "+str(i)+": ");

    print(variableArray);
    print(valueArray);

    #begin gaussian elimination
    #foreach row, row 2 = row 2 minus the normalized value from row 1.
    #same for each column horizontally until normalized
    for iteration in range (width):
        for row in range(iteration, width):
            divisor = variableArray[row][iteration];
            #normalize first row to first column
            for column in range (width):
                if divisor != 0:
                    variableArray[row][column] = variableArray[row][column]/divisor;
            if divisor != 0:
                valueArray[row] = valueArray[row]/divisor;
                    
        for row in range (iteration+1, width):
            for column in range (width):
                variableArray[row][column] -= round(variableArray[iteration][column], 6);
            valueArray[row] -= round(valueArray[iteration], 6);

    print(variableArray);
    print(valueArray);