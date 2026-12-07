


# read input as list of numbers
def read_input():
    with open("day1.txt") as file:
        content = file.read()
        return content.split()


def main(part2):
    num_inputs = read_input()
    num_map = {}
    for num_str in num_inputs:
        num_int = int(num_str)
        if num_int in num_map:
            num_map[num_int] += 1
        else:
            num_map[num_int] = 1

    # count top 3
    num_int_counts = num_map.items()
    sorted_num_ints = sorted(num_int_counts,reverse=not part2, key=lambda x: x[1])

    result = sorted_num_ints[0][0] * sorted_num_ints[1][0] * sorted_num_ints[2][0]
    print(result)


if __name__ == "__main__":
    main(part2=True)
