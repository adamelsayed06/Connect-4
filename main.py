'''
Requirements: Create a connect-4 game
Board is 7 columns and 6 rows
Two players - Red and Yellow
4 of the same chip horizontally, vertically, or diagonally wins, and the game is reset

Time to Complete: 
'''
from typing import List

def connect_4_made(board : List, starting_row : int, starting_col : int) -> bool:
    longest_horizontal_consuecutive_sequence = 0
    longest_vertical_consuecutive_sequence = 0
    longest_diagonal_consecutive_sequence = 0

    starting_player_value = board[starting_row][starting_col]

    rows = len(board)
    cols = len(board[0])

    # we're given starting node
    # we can check from starting node + 1
    # check from satrting node - 1

    longest_right_sequence = 0
    longest_left_sequence = 0

    for i in range(1, 4):
        if starting_col + i < cols and board[starting_row][starting_col + i] == starting_player_value:
            longest_right_sequence += 1
        
        if starting_col - i >= 0 and board[starting_row][starting_col - i] == starting_player_value:
            longest_left_sequence += 1

    longest_horizontal_consuecutive_sequence = longest_left_sequence + longest_right_sequence + 1

    longest_top_sequence = 0
    longest_bottom_sequence = 0

    for i in range(1, 4):
        if starting_row + i < rows and board[starting_row + i][starting_col] == starting_player_value:
            longest_bottom_sequence += 1
        
        if starting_row - i >= 0 and board[starting_row - i][starting_col] == starting_player_value:
            longest_top_sequence += 1
        
    longest_vertical_consuecutive_sequence = longest_bottom_sequence + longest_top_sequence + 1

    longest_top_right_sequence = 0
    longest_bottom_right_sequence = 0
    longest_top_left_sequence = 0
    longest_bottom_left_sequence = 0

    for i in range(1, 4):
        if starting_row + i < rows and starting_col + i < cols and board[starting_row + i][starting_col + i] == starting_player_value:
            longest_bottom_right_sequence += 1
        if starting_row - i >= 0 and starting_col + i < cols and board[starting_row - i][starting_col + i] == starting_player_value:
            longest_top_right_sequence += 1
        if starting_row + i < rows and starting_col - i >= 0 and board[starting_row + i][starting_col - i] == starting_player_value:
            longest_bottom_left_sequence += 1
        if starting_row - i >= 0 and starting_col - i >= 0 and board[starting_row - i][starting_col - i] == starting_player_value:
            longest_top_left_sequence += 1
    
    longest_diagonal_consecutive_sequence = 1 + max(longest_top_left_sequence + longest_bottom_right_sequence, longest_top_right_sequence + longest_bottom_left_sequence)

    print(f"Longest horizontal {longest_horizontal_consuecutive_sequence}")
    print(f"Longest vertical {longest_vertical_consuecutive_sequence}")
    print(f"Longest diagonal {longest_diagonal_consecutive_sequence}")
    


    if max(longest_diagonal_consecutive_sequence, max(longest_horizontal_consuecutive_sequence, longest_vertical_consuecutive_sequence)) >= 4:
        return True
    
    return False


def main():
    # RED goes first, red = 1, yellow = 2
    player_1_turn = True
    

    board = [[0] * 7 for _ in range(6)]
    # 7 rows, 6 cols

    rows = len(board)
    cols = len(board[0])
    # makes independent rows
    
    while True:
        row_placed = -1
        column_placed = int(input("What column are u placing a chip in?"))
        successful_turn_taken = False
        while not successful_turn_taken:
            for row in range(rows - 1, -1, -1):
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
        print(board)

        if connect_4_made(board, row_placed, column_placed):
            if board[row_placed][column_placed] == 1:
                print("PLAYER 1 WINS")
                break
            else:
                print("PLAYER 2 WINS")
                break

    print("PROGRAM TERMINATED")
    


if __name__ == '__main__':
    main()