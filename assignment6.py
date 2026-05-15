def get_knight_moves(row, col):
    possible_moves = []

    for dr in [2, -2, 1, -1]:
        for dc in [2, -2, 1, -1]:
            if abs(dr) != abs(dc):   
                new_row = row + dr
                new_col = col + dc

                if 0 <= new_row < 8 and 0 <= new_col < 8:
                    possible_moves.append((new_row, new_col))

    return possible_moves


row = int(input("Enter the row"))
col = int(input("Enter the column"))


moves = get_knight_moves(row, col)

print("Knight position:", (row, col))
print("Possible moves:")
for m in moves:
    print(m)