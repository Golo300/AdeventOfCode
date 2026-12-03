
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
                print(count)

    return count

if __name__ == "__main__":
    print("Day 1")
    f = open("input", "r")
    map = readInput(f)
    result = findSquares(map)
    print(result)

