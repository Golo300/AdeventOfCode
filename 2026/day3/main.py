import operator

def readInput(f):

    map = []

    for line in f:
        map.append(list(line)[:-1])

    return map

def localteAllSquares(x, y, map):
    count = 0
    for dx in range(x + 1, len(map)):
        if map[y][dx] == "#":
            dy = y + dx - x
            if dy < len(map) and map[dy][x] == "#" and map[dy][dx] == "#":
                count += 1
    return count


def findSquares(map):
    count = 0

    for i, row in enumerate(map):
        for j, k in enumerate(row):
            if k == "#":
                count += localteAllSquares(j, i , map)

    return count

def localteAllSquaresRotated(x, y, map):
    count = 0

    vectors = [] # (dx, dy)

    for i in range(y + 1, len(map)):
        for j in range(x + 1, len(map[0])):
            k = map[i][j]
            if k == "#":
                vectors.append((j - x, i - y))

    for v in vectors:
        rv = (v[0], -v[1])
        llpoint = tuple(p+q for p, q in zip((x, y), (rv[1], rv[0])))
        lrpoint = tuple(p+q for p, q in zip(llpoint, v))

        
        if 0 <= llpoint[0] < len(map[0]) and 0 <= lrpoint[0] < len(map[0]):
            if 0 <= llpoint[1] < len(map) and 0 <= lrpoint[1] < len(map):
                if map[llpoint[1]][llpoint[0]] == "#" and map[lrpoint[1]][lrpoint[0]] == "#":
                    print("point", (x, y))
                    print("v", v)
                    print("rv", rv)
                    print("p1", llpoint) # 0, 3
                    print("p2", lrpoint) # 3, 4
                    count += 1

    return count

def findRotateSquares(map):
    count = 0

    for i, row in enumerate(map):
        for j, k in enumerate(row):
            if k == "#":
                count += localteAllSquaresRotated(j, i , map)

    return count

if __name__ == "__main__":
    print("Day 3")
    f = open("input", "r")
    map = readInput(f)
    result = findRotateSquares(map)
    result += findSquares(map)
    print(result)

