
def readInput(f):

    numbers = []

    for line in f:
        numbers.append(int(line))

    return numbers

def findThreeCommon(numbers):

    values = {}

    for n in numbers:
        if n not in values.keys():
            values[n] = (1, n)
        else:
            values[n] = (values[n][0] + 1, n)

    sortedValues = values.values()
    sortedValues = sort_tuple(sortedValues)
    return sortedValues[-3][1] * sortedValues[-2][1] * sortedValues[-1][1]

def sort_tuple(to_sort):
   return tuple(sorted(to_sort, key = lambda x:x[0]))

def findThreeUnCommon(numbers):

    values = {}

    for n in numbers:
        if n not in values.keys():
            values[n] = (1, n)
        else:
            values[n] = (values[n][0] + 1, n)

    sortedValues = values.values()
    sortedValues = sort_tuple(sortedValues)
    return sortedValues[0][1] * sortedValues[1][1] * sortedValues[2][1]

if __name__ == "__main__":
    print("Day 1")
    f = open("input", "r")
    numbers = readInput(f)
    result = findThreeUnCommon(numbers)
    print(result)

