def find_squares(tree_map):
    square_count = 0
    max_x = len(tree_map[0])-1
    max_y = len(tree_map)-1
    print(f"Dimensions: {max_x}, {max_y}")

    for y in range(max_y):
        for x in range(max_x-1):
            if tree_map[y][x] == "#":
                # find a tree on the current row
                current_tree_count = 0
                first_tree_x = x
                first_tree_y = y

                for next_x in range(first_tree_x + 1, max_x):
                    # search the rest of the row for another tree
                    if tree_map[y][next_x] == "#":
                        # find the next tree on the current row
                        second_tree_x = next_x
                        second_tree_y = y
                        # calculate horizontal distance between first and second tree as side_length
                        side_length = second_tree_x - first_tree_x

                        #check if horizontal and vertical distance is possible on the grid
                        if first_tree_y+side_length <= max_y and second_tree_y+side_length <= max_y:
                            # check if a tree exists side_length below the first tree and side_length below the second tree
                            if tree_map[first_tree_y+side_length][first_tree_x] == "#" and tree_map[second_tree_y+side_length][second_tree_x] == "#":
                                current_tree_count += 1
                        
                # print(f"Trees found for {first_tree_x}, {first_tree_y}: {current_tree_count}")
                square_count += current_tree_count

    return square_count

def find_non_aligned_squares(tree_map):
    square_count = 0
    max_x = len(tree_map[0])-1
    max_y = len(tree_map)-1
    for y in range(max_y):
        for x in range(max_x):
            if tree_map[y][x] == "#":
                # find a tree on the current row
                current_tree_count = 0
                first_tree_x = x
                first_tree_y = y
                first_tree = first_tree_x, first_tree_y

                # find all trees down and to the right
                for next_y in range(first_tree_y, max_y):
                    for next_x in range(first_tree_x, max_x):
                        if (next_x, next_y) != (first_tree_x, first_tree_y):
                            if tree_map[next_y][next_x] == "#":
                                second_tree_x = next_x
                                second_tree_y = next_y
                                # calculate x_distance and y_distance
                                x_dist = second_tree_x - first_tree_x
                                
                                y_dist = second_tree_y - first_tree_y
                                print(x_dist, y_dist)
                                if first_tree_x - x_dist >= 0 and second_tree_y + y_dist <= max_y:
                                    # translate both trees down and left
                                    if tree_map[first_tree_y+y_dist][first_tree_x - x_dist] == "#" and tree_map[second_tree_y+y_dist][second_tree_x-x_dist] == "#":
                                        current_tree_count += 1
                # print(f"Trees found for {first_tree_x}, {first_tree_y}: {current_tree_count}")
                square_count += current_tree_count
    return square_count

            


if __name__ == "__main__":
    with open("./example.txt", "r") as f:
        tree_map = f.readlines()
    square_count = find_squares(tree_map)
    print(f"Answer #1: {square_count}")
    non_aligned_square_count = find_non_aligned_squares(tree_map)
    print(f"Answer #2: {non_aligned_square_count}")