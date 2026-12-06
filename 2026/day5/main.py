import sys

sys.setrecursionlimit(10000)

def readInput(f):

    instructions = []

    for line in f:
        instructions.extend(line.replace("\n", "").split(" "))

    return instructions

def process(input, inst: list) -> int:

    if len(inst) == 3:
        if inst == 0:
            return int(inst[1])
        else:
            return int(str(input) + inst[1])

    if inst[1] == "*":
        return input * int(inst[2])

    if inst[1] == "/":
        return input // int(inst[2])

    if inst[2] == "-":
        return int(str(input).replace(inst[1], inst[4]))

    if inst[1] == "o":
        return int(oct(input)[2:])

    if inst[1] == "b":
        if len(str(input)) == 1:
            return 0
        else:
            return int(str(input)[:-1])
    
    return 0

def computeNext(c, instructions, res):

    res.add(c)

    for i in range(len(instructions)):
        next = process(c, instructions[i])

        if len(str(next)) > 4:
            continue
        if next in res:
            continue
        if next == 0:
            continue

        computeNext(next, instructions, res)

def allPossibleCom(instructions):

    com = set()
    result = 0
    computeNext(0, instructions, com)
    print(com)

    for r in com:
        result += r

    return result

def possilbeCom(instructions):

    com = set()
    cur = 0
    result = 0

    for i in range(len(instructions)):
        cur = 0
        cur = process(cur, instructions[i])
        com.add(cur)

        for j in range(len(instructions)):
            tmp1 = cur
            cur = process(cur, instructions[j])
            com.add(cur)

            for k in range(len(instructions)):
                com.add(process(cur, instructions[k]))

            cur = tmp1

    for r in com:
        result += r

    return result

if __name__ == "__main__":
    print("Day 1")
    f = open("input", "r")
    instructions = readInput(f)
    print(instructions)
    result = allPossibleCom(instructions)
    print(result)

