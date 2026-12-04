def find_squares(tree_map):
    square_count = 0
    tree_coords = []
    for y in range(len(tree_map)):
        for x in range(len(tree_map[0])):
            if tree_map[y][x] == "#":
                tree_coords.append((x, y))
    
    for x1, y1 in tree_coords:
        for x2, y2 in tree_coords:
            if x1==x2 and y1<y2:
                d = y2-y1
                if (x2+d, y2) in tree_coords and (x1+d, y2) in tree_coords:
                    square_count += 1

    
    return square_count

def find_non_aligned_squares(tree_map):
    square_count = 0
    tree_coords = []
    for y in range(len(tree_map)):
        for x in range(len(tree_map[0])):
            if tree_map[y][x] == "#":
                tree_coords.append((x, y))

    for x1, y1 in tree_coords:
        for x2, y2 in tree_coords:
            if x1<=x2 and y1<y2:
                dy = y2-y1
                dx = x2-x1
                if (x2-dy, y2+dx) in tree_coords and (x1-dy, y1+dx) in tree_coords:
                    square_count += 1
    return square_count


            


if __name__ == "__main__":
    with open("./input.txt", "r") as f:
        tree_map = f.read().splitlines()
    square_count = find_squares(tree_map)
    print(f"Answer #1: {square_count}")
    non_aligned_square_count = find_non_aligned_squares(tree_map)
    print(f"Answer #2: {non_aligned_square_count}")