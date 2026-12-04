
def readInput(f):

    barcodes = []

    for line in f:
        barcodes.extend(line.replace("\n", ""))

    return barcodes

def calculateMinSeq(barcode):

    l = len(barcode)

    for i in range(1, l):
        isSmallest = True
        currentCode = list(barcode[:i])
        for j in range(i, l):
            check =  barcode[j] 
            base = currentCode[j % i]

            if check == "?":
                pass
            elif base == "?":
                currentCode[j % i] = check
            elif check != base:
                isSmallest = False
                break

        if isSmallest:
            return i

    return l

if __name__ == "__main__":
    print("Day 3")
    f = open("input", "r")
    barcode = readInput(f)
    result = 0
    result = calculateMinSeq(barcode)

    print(result)

