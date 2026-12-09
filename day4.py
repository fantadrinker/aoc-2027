import math

def read():
    with open("day4.txt") as file:
        all_text = file.read()
        return all_text.split()

def solve(text):
    # minimum length of instruction that repeats
    # ?rv
    # vr? (reverse ideal)
    #   vr? (worst case)
    # try to match as many as possible while shifting back
    for i in range(len(text)):
        # see if i length can repeat itself
        found = True
        pattern_len = i+1
        pattern = text[:pattern_len]
        # then try to repeat it over
        repeated_times = math.ceil(len(text)/pattern_len)
        interpolated = pattern * repeated_times
        # print(f"trying pattern {pattern} for {text}, {interpolated}")
        print(f"trying {pattern_len} characters long pattern")

        # first pass to try and guess all the question marks
        j = 0
        for ch in text:
            pattern_pos = j % pattern_len
            if interpolated[j] == "?" and ch != "?":
                pattern = pattern[:pattern_pos] + ch + pattern[pattern_pos+1:] if pattern_pos < pattern_len else ""
                interpolated = pattern * repeated_times
            elif interpolated[j] == ch:
                j += 1
                continue
            elif ch == "?" and interpolated[j] != "?":
                j += 1
                continue 
            else:
                # print(f"breaking, {ch} and {interpolated[j]} at {j} doesn't match")
                found = False
                break
            j += 1

        if found:
            print(f"pattern for {text} is {pattern}")
            return pattern_len
    print(f"unable to find pattern for {text}")
    return -1


def main(part2 = False):
    texts = read()
    results = 0
    if not part2:
        for text in texts:
            result = solve(text)
            results += result
        print(results)

    result = solve("".join(texts))
    print(result)



if __name__ == "__main__":
    main()
