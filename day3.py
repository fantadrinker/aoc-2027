


def read():
    with open("day3.txt") as file:
        text = file.read()
        return text.split()

def get_2_corners(corner1, corner2, part2 = False):
    x1, y1 = corner1
    x2, y2 = corner2
    if x2 <= x1 or y2 < y1:
        return None, None
    if (x2 - x1) != (y2 - y1) and not part2:
        return None, None
    # part 2
    # first get diagnal vector
    vec = (x2-x1, y2-y1)
    opposite = (y1-y2, x2-x1)
    middle = ((x2 + x1)/2, (y2 + y1)/2)
    # test - top = (x1, y2)
    top = (middle[0] + opposite[0]/2, middle[1] + opposite[1]/2)
    # test - bottom = (x2, y1)
    bottom = (middle[0] - opposite[0]/2, middle[1]-opposite[1]/2)
    return top, bottom




def main(part2 = False):
    puzzle = read()
    # first get all the shell coordinates
    shell_coords = []
    num_squares = 0
    for i, line in enumerate(puzzle):
        for j, symb in enumerate(line):
            if symb == "#":
                shell_coords.append((i,j))
    print(shell_coords)
    for i in range(len(shell_coords)):
        for j in range(i+1, len(shell_coords)):
            top, bottom = get_2_corners(shell_coords[i], shell_coords[j], part2)
            if top == None or bottom == None:
                continue
            if top in shell_coords and bottom in shell_coords:
                num_squares += 1
    print(num_squares)



if __name__ == "__main__":
    main(part2=True)
