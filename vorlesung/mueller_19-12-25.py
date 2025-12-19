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


def is_valid(board, row, col, num):
    #Check row
    if num in board[row]:
        return False
    
    #Check column  
    for line in board:
        if line[col] == num:
            return False
        
    #Check square
    col = 3 * (col // 3)
    row = 3 * (row // 3)
    for r in range(row, row + 3):
        for c in range(col, col + 3):
            if board[r][c] == num:
                return False
            
    return True

counter = 0
def solve(board):
    global counter
    counter += 1
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                for num in range(1, 10):
                    if is_valid(board, r, c, num):
                        board[r][c] = num
                        if solve(board):
                            return True
                        board[r][c] = 0
                return False
    return True
    # Iterate over all rows and columns
    # Find an empty cell (element equals 0)
    # iterate all possible mumbers(range(1,10))
    # check if number can be placed
    # if so, place it and call solve recursively
    # If board is solved (return value true), return true itself
    # if not, continue with next number 
    # if all numbers haven been tested without sucess, return False   

    # return true 

if solve(board):
    for row in board:
        print(row)
    print(counter)
