board = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 3, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
]


def check_is_valid(board, row, col, num):
    
    for i in board[row]:
        if num == i:
            return False
        
    
    for j in board:
        if num == j[col]:
            return False

    
    # pass

print(check_is_valid(board, 0, 2,3))

slicer = len(board)/3

boxen1 = []


j = 0
for i in range(3, len(board)+1, 3):
    boxen1.append(board[j:i])
    j = i
    # for i in board[]
    # print(board[])

print(boxen1[0])

final_boxen = []

j = 0 
k = 3
for i in range(0, len(boxen1)):
    for tripel in range(0, 3):
        boxen1[i][j:k]
        j = k
        k += j

    # final_boxen.append()
    