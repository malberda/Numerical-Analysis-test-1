

singleDigitWords = ['', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']
doubleDigitWords = ['', 'ten', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety']
tripleDigitWords = ['', 'onehundred', 'twohundred', 'threehundred', 'fourhundred', 'fivehundred', 'sixhundred', 'sevenhundred', 'eighthundred', 'ninehundred']
specialWords = ['', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen']
    
def generateNumberWord(number):
    stringNum = str(number)
    digits = len(stringNum) #number of digits in the integer
    match digits:
        case 1:
            return singleDigitWords[number]
        case 2:
            if number == 10:
                return 'ten'
            elif number <20:
                return specialWords[int(stringNum[digits-1])]
            else:
                return doubleDigitWords[int(stringNum[digits-2])]+generateNumberWord(int(stringNum[digits-1])) #recurse back for single digits
        case 3:
            if stringNum[digits-2] != '0' or stringNum[digits-1] != '0':
                return tripleDigitWords[int(stringNum[digits-3])]+'and'+generateNumberWord(int(stringNum[digits-2]+stringNum[digits-1])) #recurse back to double/single digits
            else:
                return tripleDigitWords[int(stringNum[digits-3])]
        case 4:
            return 'onethousand'

longString = ''
for i in range(1,1001):
    longString += generateNumberWord(i)
print(len(longString.strip()))