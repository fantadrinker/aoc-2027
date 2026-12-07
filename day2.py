

def read():
    # return 1 line of string
    with open("day2.txt") as file:
        input_line = file.read()
        return input_line.strip()


def main(part2 = False):
    all_inst = read()
    if part2:
        all_inst = rearrange(all_inst)
    print(all_inst)
    mask = "roygbv"
    total_dist = 0
    curr_ind = 0
    for inst in all_inst:
        ind = mask.find(inst)
        if ind == -1:
            print(f"cannot find instruction {ind}")
            continue
        if ind > curr_ind:
            travel_dist = (ind - curr_ind)
        else:
            travel_dist = (ind + 6 - curr_ind)
        # print(f"travelled {travel_dist} from {total_dist} for {inst}")
        total_dist += travel_dist
        curr_ind = ind

    print(total_dist)


def rearrange(original):
    # count number of r, o, y, g, b and v
    inst_dict = {}
    for inst in original:
        if inst in inst_dict:
            inst_dict[inst] += 1
        else:
            inst_dict[inst] = 1

    mask_reverse = "rvbgyo"
    rearranged = ""
    for item in mask_reverse:
        if item in inst_dict:
            rearranged = rearranged + item * inst_dict[item]
    return rearranged

if __name__ == "__main__":
    main(part2=True)
