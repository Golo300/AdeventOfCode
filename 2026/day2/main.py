
def readInput(f):

    program = []

    for line in f:
        program = list(line)[:-1]

    return program

def executeProgramm(program):
    state = 0
    distanceCoverd = 0
    distanceMap = {
            "r": 0,
            "o": 1,
            "y": 2,
            "g": 3,
            "b": 4,
            "v": 5
            }
    for i in program:
        d = distanceMap[i]
        dif = d - state
        if dif <= 0:
            dif = len(distanceMap.values()) + dif
        state = d
        distanceCoverd += dif

    return distanceCoverd

def rearange(program):

    distance = 0
    state = 0
    count = {}

    distanceMap = {
            "r": 0,
            "o": 1,
            "y": 2,
            "g": 3,
            "b": 4,
            "v": 5
            }

    for i in program:
        key = distanceMap[i]
        if key not in count:
            count[key] = 1
        else:
            count[key] += 1

    for _ in range(count[0]):
        distance += len(distanceMap.keys())

    count.pop(0, None)
    # print(distance)

    for i in sorted(count.keys(), reverse=True):
        print(distance)
        if state == 0:
            distance += 5
        else:
            distance += len(distanceMap.values()) - (state - i)
        print(distance)
        state = i
        distance += len(distanceMap.keys()) * (count[i] - 1)

    return distance

if __name__ == "__main__":
    print("Day 1")
    f = open("input", "r")
    program = readInput(f)
    print(program)
    result = rearange(program)
    print(result)

