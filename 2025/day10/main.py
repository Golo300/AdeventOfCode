
# [.###.#..] (0,2,3,4,6,7) (1,2,4,5,6) (1,3,4,5,7) (0,2,4) (4,7) (0,1,4,6) (1,2,3,4,5,7) (2,4,7) {29,44,42,26,66,27,30,36}
import itertools

import ast

def parse_tuple(string):
    try:
        s = ast.literal_eval(str(string))
        if type(s) == tuple:
            return s
        return
    except:
        return

def readInput(f):

    machines = []

    for line in f:
        stringLine = line.split(" ")

        conf = stringLine[0]
        conf = conf.replace("[", "")
        conf = conf.replace("]", "")
        conf = conf.replace(".", "0")
        conf = conf.replace("#", "1")
        conf = list(conf)
        conf = [int(x) for x in conf]

        buttons = []

        for b in stringLine[1:-1]:
            if len(b) == 3:
                button = (int(b[1]),)
                buttons.append(button)
            else:
                buttons.append(parse_tuple(b))

        machines.append([conf, buttons])

    return machines

def createNextLayer(l, buttons, state):
    nextState = []

    for s in state:
        for i in buttons:
            combination = s[:]
            for element in i:
                combination[element] = (combination[element] + 1) % 2
            nextState.append(combination)

    return nextState


def minimalPresses(machine):

    conf = machine[0]
    buttons = machine[1:][0]

    print(conf, buttons)

    cur = [[0 for _ in range(len(conf))]]

    c = 1
    while True:
        nextLayer = createNextLayer(len(conf), buttons, cur)
        nextLayer.sort()
        cur = list(k for k,_ in itertools.groupby(nextLayer))
        if conf in nextLayer:
            print("here")
            return c
        c += 1

if __name__ == "__main__":

    print("Day 10")
    f = open("input")
    machines = readInput(f) 
    r = 0
    for m in machines:
        res = minimalPresses(m)
        print(res)
        r += res
    print(r)

