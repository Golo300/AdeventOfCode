from itertools import combinations

def readInput(f):

    corList = []

    for line in f:
        corList.append(tuple([int(x) for x in line.split(",")]))

    return corList

def findLargest(corList):

    result = 0

    for combo in combinations(corList, 2):
        cor1, cor2 = combo
        surface = (abs(cor1[0]) - abs(cor2[0]) + 1) * (abs(cor1[1]) - abs(cor2[1]) + 1)
        if surface > result:
            result = surface

    return result

def fillIn(corList):
    pass

if __name__ == "__main__":
    print("Day 1")
    f = open("input", "r")
    corList = readInput(f)
    result = findLargest(corList)
    print(result)
