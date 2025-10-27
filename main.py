import numpy as np


#get width/height of matrix
width = '3'; #test value
#width = input("Enter your width: ");
if not width.isnumeric():
    print("please insert number for matrix width");
else: 
    width = int(width);
    #intiate arrays
    variableArray = np.zeros([width, width])
    valueArray = np.zeros([width]);
    #iterate through width by width and get values for gaussian matrix
    for i in range(width):
        for j in range(width):
            variableArray[i][j] = i+j+2; #test values
            #variableArray[i][j] = douinput("enter your value for position "+str(i)+" "+str(j)+": ");
    
    #iterate through width and get values 
    for i in range(width):
        valueArray[i] = i+1; #test valuesle
        #valueArray[i] = input("enter your value for value "+str(i)+": ");

    print(variableArray);
    print(valueArray);

    #begin gaussian elimination
    #foreach row, row 2 = row 2 minus the normalized value from row 1.
    #same for each column horizontally until normalized
    for index in range (width):
        for i in range(index, width):
            divisor = variableArray[i][0];
            #normalize first row to first column
            for j in range (width):
                if divisor != 0:
                    variableArray[i][j] = variableArray[i][j]/divisor;
                    valueArray[j] = valueArray[j]/divisor;

        print(variableArray);
        print(valueArray);
                
        for i in range (index+1, width):
            for j in range (width):
                variableArray[i][j] -= variableArray[i-1][j];
                valueArray[i] -= valueArray[i-1];

