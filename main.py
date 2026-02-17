'''
Requirements: Create a connect-4 game
Board is 7 columns and 6 rows
Two players - Red and Yellow
4 of the same chip horizontally, vertically, or diagonally wins, and the game is reset

Time to Complete: 
'''

def main():
    # RED goes first, red = 1, yellow = 2
    player_1_turn = True
    board = [[0] * 7] * 6
    rows = len(board)
    cols = len(board[0])

    while True:
        row_placed = -1
        column_placed = int(input("What column are u placing a chip in?"))
        successful_turn_taken = False
        while not successful_turn_taken:
            for row in range(rows, -1, -1):
                if board[row][column_placed] == 0:
                    if player_1_turn:
                        board[row][column_placed] = 1
                        row_placed = row
                        successful_turn_taken = True
                        break
                    else:
                        board[row][column_placed] = 2
                        row_placed = row
                        successful_turn_taken = True
                        break

        player_1_turn = not player_1_turn

        if connect_4_made(board, row_placed, column_placed):
            if board[row][column_placed] == 1:
                print("PLAYER 1 WINS")
                break
            else:
                print("PLAYER 2 WINS")
                break

    print("PROGRAM TERMINATED")
    


if __name__ == '__main__':
    main()